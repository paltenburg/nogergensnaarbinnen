"""Regression tests: PDOK geocodes must match the complete BAG house number."""
import io
import json
import unittest
from urllib.parse import parse_qs, urlsplit
from unittest.mock import patch

from scripts import geocode


def candidate(number, letter="", addition="", street="Kleinzand"):
    return {
        "type": "adres",
        "woonplaatsnaam": "Sneek",
        "straatnaam": street,
        "huisnummer": number,
        "huisletter": letter,
        "huisnummertoevoeging": addition,
        "centroide_ll": "POINT(5.662485 53.0325694)",
        "weergavenaam": f"{street} {number}{letter}, 8601BE Sneek",
    }


class PdokRequestTests(unittest.TestCase):
    def test_request_filters_address_before_checking_for_truncation(self):
        docs = [candidate(1)]
        with patch.object(geocode, "urlopen", return_value=io.StringIO(json.dumps({
            "response": {"numFound": 1, "docs": docs}
        }))) as opened:
            self.assertEqual(geocode.request("Dorpsstraat", 81, "Hoorn", "Terschelling"), docs)
        params = parse_qs(urlsplit(opened.call_args.args[0].full_url).query)
        self.assertEqual(params["q"], ["*"])
        self.assertCountEqual(params["fq"], [
            "type:adres", "huisnummer:81", 'straatnaam:"Dorpsstraat"',
            'woonplaatsnaam:"Hoorn"', 'gemeentenaam:"Terschelling"',
        ])

    def test_truncated_result_never_claims_unique_address_or_retries(self):
        with patch.object(geocode, "urlopen", return_value=io.StringIO(json.dumps({
            "response": {"numFound": 102, "docs": [candidate(1)]}
        }))) as opened, patch("builtins.print"):
            self.assertIsNone(geocode.request("Kleinzand", 1, "Sneek"))
        opened.assert_called_once()


class ExactBagAddressTests(unittest.TestCase):
    def locate(self, address, candidates):
        with patch.object(geocode, "request", return_value=candidates):
            return geocode.geo({"address": address, "city": "Sneek"})

    def test_duplicate_alias_never_queries_pdok(self):
        with patch.object(geocode, "request") as req:
            location, reason = geocode.geo({
                "id": "alias", "duplicate_of": "canonical",
                "address": "Dorpsstraat 81", "city": "Hoorn",
            })
        self.assertIsNone(location)
        self.assertEqual(reason, "duplicate-alias")
        req.assert_not_called()

    def test_unverified_venue_address_never_queries_pdok(self):
        with patch.object(geocode, "request") as req:
            location, reason = geocode.geo({
                "name": "Unverified café", "address": "Kleinzand 1",
                "city": "Sneek", "geocode_blocked": True,
            })
        self.assertIsNone(location)
        self.assertEqual(reason, "address-unverified")
        req.assert_not_called()

    def test_range_is_not_silently_mapped_to_first_number(self):
        self.assertIsNone(geocode.addr_parts("Harinxmastrjitte 69-73"))
        self.assertIsNone(geocode.addr_parts("Greate Buorren 4–8"))
        location, reason = self.locate("Kleinzand 1-3", [candidate(1)])
        self.assertIsNone(location)
        self.assertEqual(reason, "no-number-or-unparseable-address")

    def test_numeric_addition_is_not_silently_discarded(self):
        self.assertIsNone(geocode.addr_parts("Kleinzand 1-001"))

    def test_simple_number_and_letter_still_parse(self):
        self.assertEqual(geocode.addr_parts("Kleinzand 4B"), ("Kleinzand", 4, "b"))
        self.assertEqual(geocode.addr_parts("Kleinzand 1"), ("Kleinzand", 1, ""))

    def test_hyphenated_single_letter_is_exact_house_letter(self):
        self.assertEqual(geocode.addr_parts("Voorstraat 65-A"), ("Voorstraat", 65, "a"))
        self.assertEqual(geocode.addr_parts("Syl 12 - A"), ("Syl", 12, "a"))
        self.assertEqual(geocode.addr_parts("Voorstraat 65A"), ("Voorstraat", 65, "a"))
        location, reason = self.locate("Kleinzand 4-B", [candidate(4, "B")])
        self.assertEqual(reason, "ok")
        self.assertEqual(location["matched_address"], "Kleinzand 4B, 8601BE Sneek")

    def test_hyphenated_letter_never_accepts_plain_number(self):
        location, reason = self.locate("Kleinzand 4-B", [candidate(4, "")])
        self.assertIsNone(location)
        self.assertEqual(reason, "no-exact-PDOK-match")
        self.assertIsNone(geocode.addr_parts("Kleinzand 4-"))
        self.assertIsNone(geocode.addr_parts("Kleinzand 4-12"))

    def test_plain_number_skips_a_and_uses_exact_number(self):
        location, reason = self.locate("Kleinzand 1", [
            candidate(1, "A"), candidate(1, ""), candidate(1, "B"),
        ])
        self.assertEqual(reason, "ok")
        self.assertEqual(location["matched_address"], "Kleinzand 1, 8601BE Sneek")

    def test_plain_number_never_accepts_a(self):
        location, reason = self.locate("Kleinzand 1", [candidate(1, "A")])
        self.assertIsNone(location)
        self.assertEqual(reason, "no-exact-PDOK-match")

    def test_plain_number_never_accepts_numeric_addition(self):
        location, reason = self.locate("Kleinzand 1", [candidate(1, addition="001")])
        self.assertIsNone(location)
        self.assertEqual(reason, "no-exact-PDOK-match")

    def test_letter_must_match_exactly(self):
        location, reason = self.locate("Kleinzand 4B", [candidate(4, "a"), candidate(4, "B")])
        self.assertEqual(reason, "ok")
        self.assertEqual(location["matched_address"], "Kleinzand 4B, 8601BE Sneek")

    def test_letter_cannot_be_substituted(self):
        location, reason = self.locate("Kleinzand 4B", [candidate(4, "a")])
        self.assertIsNone(location)
        self.assertEqual(reason, "no-exact-PDOK-match")

    def test_near_matching_street_is_rejected(self):
        location, reason = self.locate("Kleinzand 1", [
            candidate(1, street="Kleinzandt"),
        ])
        self.assertIsNone(location)
        self.assertEqual(reason, "no-exact-PDOK-match")

    def test_normalized_street_case_and_punctuation_are_accepted(self):
        location, reason = self.locate("Kleinzand 1", [
            candidate(1, street="KLEINZAND"),
        ])
        self.assertEqual(reason, "ok")
        self.assertIsNotNone(location)

    def test_wrong_city_is_rejected(self):
        wrong = dict(candidate(1), woonplaatsnaam="Leeuwarden")
        location, reason = self.locate("Kleinzand 1", [wrong])
        self.assertIsNone(location)
        self.assertEqual(reason, "no-exact-PDOK-match")

    def test_multiple_exact_addresses_are_ambiguous(self):
        location, reason = self.locate("Kleinzand 1", [candidate(1), candidate(1)])
        self.assertIsNone(location)
        self.assertEqual(reason, "ambiguous-PDOK-match")

    def test_malformed_candidate_is_ignored(self):
        location, reason = self.locate("Kleinzand 1", [None, "invalid", candidate(1)])
        self.assertEqual(reason, "ok")
        self.assertIsNotNone(location)

    def test_wrong_type_is_rejected(self):
        location, reason = self.locate("Kleinzand 1", [
            dict(candidate(1), type="weg"),
        ])
        self.assertIsNone(location)
        self.assertEqual(reason, "no-exact-PDOK-match")

    def test_out_of_bounds_coordinates_are_rejected(self):
        location, reason = self.locate("Kleinzand 1", [
            dict(candidate(1), centroide_ll="POINT(10 60)"),
        ])
        self.assertIsNone(location)
        self.assertEqual(reason, "no-exact-PDOK-match")

    def test_disambiguated_hoorn_requires_correct_municipality(self):
        # Hoorn in Terschelling and Hoorn in Noord-Holland must never mix.
        address = "Dorpsstraat 81"
        place = {"address": address, "city": "Hoorn (Terschelling)"}
        wrong = {
            "type": "adres", "woonplaatsnaam": "Hoorn",
            "gemeentenaam": "Hoorn", "straatnaam": "Dorpsstraat",
            "huisnummer": 81, "huisletter": "", "huisnummertoevoeging": "",
            "centroide_ll": "POINT(5.662485 53.0325694)",
            "weergavenaam": "Dorpsstraat 81, Hoorn",
        }
        correct = dict(wrong, gemeentenaam="Terschelling",
                       weergavenaam="Dorpsstraat 81, Hoorn (Terschelling)")
        with patch.object(geocode, "request", return_value=[wrong, correct]) as req:
            location, reason = geocode.geo(place)
        self.assertEqual(reason, "ok")
        self.assertEqual(location["matched_address"], correct["weergavenaam"])
        self.assertEqual(req.call_args.args, ("Dorpsstraat", 81, "Hoorn", "Terschelling"))

    def test_disambiguated_hoorn_does_not_accept_other_municipality(self):
        wrong = {
            "type": "adres", "woonplaatsnaam": "Hoorn",
            "gemeentenaam": "Hoorn", "straatnaam": "Dorpsstraat",
            "huisnummer": 81, "huisletter": "", "huisnummertoevoeging": "",
            "centroide_ll": "POINT(5.662485 53.0325694)",
        }
        with patch.object(geocode, "request", return_value=[wrong]):
            location, reason = geocode.geo({
                "address": "Dorpsstraat 81", "city": "Hoorn (Terschelling)"
            })
        self.assertIsNone(location)
        self.assertEqual(reason, "no-exact-PDOK-match")

    def test_qualified_village_rejects_missing_municipality(self):
        missing = {
            "type": "adres", "woonplaatsnaam": "Hoorn",
            "straatnaam": "Dorpsstraat", "huisnummer": 81,
            "huisletter": "", "huisnummertoevoeging": "",
            "centroide_ll": "POINT(5.662485 53.0325694)",
        }
        with patch.object(geocode, "request", return_value=[missing]):
            location, reason = geocode.geo({
                "address": "Dorpsstraat 81", "city": "Hoorn (Terschelling)"
            })
        self.assertIsNone(location)
        self.assertEqual(reason, "no-exact-PDOK-match")


if __name__ == "__main__":
    unittest.main()
