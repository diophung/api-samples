"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import xml.etree.ElementTree as ET
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def packages(path, name):
    root = ET.parse(ROOT / path)
    return [entry.get("version") or entry.get("Version") for entry in root.iter()
            if (entry.get("id") or entry.get("Include")) == name]


def references(path, package):
    project = ET.parse(ROOT / path)
    pattern = rf"[\\/]packages[\\/]{re.escape(package)}\.(\d+(?:\.\d+)+)[\\/]"
    return [match[1] for entry in project.findall(".//{*}HintPath")
            if (match := re.search(pattern, entry.text, re.IGNORECASE))]


class DependencySecurity(unittest.TestCase):
    def test_google_apis_youtube_samples_playlists_newtonsoft_json(self):
        values = packages("dotnet/Google.Apis.YouTube.Samples.Playlists/packages.config", "Newtonsoft.Json")
        self.assertTrue(values, "Missing Google.Apis.YouTube.Samples.Playlists Newtonsoft.Json")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))

    def test_google_apis_youtube_samples_playlists_log4net(self):
        values = packages("dotnet/Google.Apis.YouTube.Samples.Playlists/packages.config", "log4net")
        self.assertTrue(values, "Missing Google.Apis.YouTube.Samples.Playlists log4net")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.0.10"))

    def test_google_apis_youtube_samples_playlists_newtonsoft_json_reference(self):
        values = references("dotnet/Google.Apis.YouTube.Samples.Playlists/Google.Apis.YouTube.Samples.Playlists.csproj", "Newtonsoft.Json")
        self.assertTrue(values, "Missing Google.Apis.YouTube.Samples.Playlists Newtonsoft.Json reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))

    def test_google_apis_youtube_samples_playlists_log4net_reference(self):
        values = references("dotnet/Google.Apis.YouTube.Samples.Playlists/Google.Apis.YouTube.Samples.Playlists.csproj", "log4net")
        self.assertTrue(values, "Missing Google.Apis.YouTube.Samples.Playlists log4net reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.0.10"))

    def test_google_apis_youtube_samples_search_newtonsoft_json(self):
        values = packages("dotnet/Google.Apis.YouTube.Samples.Search/packages.config", "Newtonsoft.Json")
        self.assertTrue(values, "Missing Google.Apis.YouTube.Samples.Search Newtonsoft.Json")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))

    def test_google_apis_youtube_samples_search_log4net(self):
        values = packages("dotnet/Google.Apis.YouTube.Samples.Search/packages.config", "log4net")
        self.assertTrue(values, "Missing Google.Apis.YouTube.Samples.Search log4net")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.0.10"))

    def test_google_apis_youtube_samples_search_newtonsoft_json_reference(self):
        values = references("dotnet/Google.Apis.YouTube.Samples.Search/Google.Apis.YouTube.Samples.Search.csproj", "Newtonsoft.Json")
        self.assertTrue(values, "Missing Google.Apis.YouTube.Samples.Search Newtonsoft.Json reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))

    def test_google_apis_youtube_samples_search_log4net_reference(self):
        values = references("dotnet/Google.Apis.YouTube.Samples.Search/Google.Apis.YouTube.Samples.Search.csproj", "log4net")
        self.assertTrue(values, "Missing Google.Apis.YouTube.Samples.Search log4net reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.0.10"))

    def test_google_apis_youtube_samples_upload_newtonsoft_json(self):
        values = packages("dotnet/Google.Apis.YouTube.Samples.Upload/packages.config", "Newtonsoft.Json")
        self.assertTrue(values, "Missing Google.Apis.YouTube.Samples.Upload Newtonsoft.Json")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))

    def test_google_apis_youtube_samples_upload_log4net(self):
        values = packages("dotnet/Google.Apis.YouTube.Samples.Upload/packages.config", "log4net")
        self.assertTrue(values, "Missing Google.Apis.YouTube.Samples.Upload log4net")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.0.10"))

    def test_google_apis_youtube_samples_upload_newtonsoft_json_reference(self):
        values = references("dotnet/Google.Apis.YouTube.Samples.Upload/Google.Apis.YouTube.Samples.Upload.csproj", "Newtonsoft.Json")
        self.assertTrue(values, "Missing Google.Apis.YouTube.Samples.Upload Newtonsoft.Json reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))

    def test_google_apis_youtube_samples_upload_log4net_reference(self):
        values = references("dotnet/Google.Apis.YouTube.Samples.Upload/Google.Apis.YouTube.Samples.Upload.csproj", "log4net")
        self.assertTrue(values, "Missing Google.Apis.YouTube.Samples.Upload log4net reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.0.10"))

    def test_dotnet_newtonsoft_json(self):
        values = packages("dotnet/packages.config", "Newtonsoft.Json")
        self.assertTrue(values, "Missing dotnet Newtonsoft.Json")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))

    def test_dotnet_log4net(self):
        values = packages("dotnet/packages.config", "log4net")
        self.assertTrue(values, "Missing dotnet log4net")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.0.10"))

    def test_dotnet_newtonsoft_json_reference(self):
        values = references("dotnet/dotnet.csproj", "Newtonsoft.Json")
        self.assertTrue(values, "Missing dotnet Newtonsoft.Json reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("13.0.1"))

    def test_dotnet_log4net_reference(self):
        values = references("dotnet/dotnet.csproj", "log4net")
        self.assertTrue(values, "Missing dotnet log4net reference")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.0.10"))


if __name__ == "__main__":
    unittest.main()
