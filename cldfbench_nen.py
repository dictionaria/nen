import pathlib

from pydictionaria.preprocess_lib import marker_fallback_sense, marker_fallback_entry
from pydictionaria.dataset import Dataset as BaseDataset


def preprocess(entry):
    entry = marker_fallback_entry(entry, 'lx', 'lx_Nen')
    entry = marker_fallback_entry(entry, 'lx', 'lc')
    entry = marker_fallback_sense(entry, 'de', 'ge')
    return entry


class Dataset(BaseDataset):
    dir = pathlib.Path(__file__).parent
    id = "nen"

    def cmd_makecldf(self, args):
        with self.cldf_log() as cldf_log:
            tables = self.process_sfm(self.get_sfm(preprocessor=preprocess), cldf_log)
            tables.media = list(self.media_catalog.iter_media_rows(self.md.language.id))
            self.media_catalog.add_derived_media_references(tables.senses)
            self.media_catalog.add_derived_media_references(tables.entries)

            self.make_schema(args.writer.cldf, tables)

            tables.ensure_required_columns(args.writer.cldf, cldf_log)
            tables.remove_senseless_entries(cldf_log)

        self.add_properties(args.writer.cldf)

        args.writer.objects['LanguageTable'] = [self.md.language_row()]
        tables.write(args.writer)
