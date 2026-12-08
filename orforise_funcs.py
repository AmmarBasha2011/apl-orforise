"""مولّد تلقائياً — مكتبة orforise لـ APL.

مكتبة ORForise للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ORForise، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ORFORISE_FUNCS = {
    "OR_فوريس_GFF_ادير_بارس_بلين_جف_إلى_مابينج": "ORForise.GFF_Adder.parse_plain_gff_to_mapping",
    "OR_فوريس_GFF_ادير_بروفيل": "ORForise.GFF_Adder.profile",
    "OR_فوريس_GFF_ادير_جف_ادير": "ORForise.GFF_Adder.gff_adder",
    "OR_فوريس_GFF_ادير_جف_وريتير": "ORForise.GFF_Adder.gff_writer",
    "OR_فوريس_GFF_ادير_سانيتيس_اتر_قيمة": "ORForise.GFF_Adder.sanitise_attr_value",
    "OR_فوريس_GFF_ادير_كومبوت_فرام": "ORForise.GFF_Adder.compute_frame",
    "OR_فوريس_GFF_ادير_مين": "ORForise.GFF_Adder.main",
    "OR_فوريس_OR_فوريس_اناليسيس_جينوم_ميتريكس_إيقاف_كودون_عدد": "ORForise.ORForise_Analysis.genome_Metrics.stop_Codon_Count",
    "OR_فوريس_OR_فوريس_اناليسيس_جينوم_ميتريكس_بدء_كودون_عدد": "ORForise.ORForise_Analysis.genome_Metrics.start_Codon_Count",
    "OR_فوريس_OR_فوريس_اناليسيس_جينوم_ميتريكس_جك_عدد": "ORForise.ORForise_Analysis.genome_Metrics.gc_count",
    "OR_فوريس_OR_فوريس_اناليسيس_جينوم_ميتريكس_جينوم_ميتريكس": "ORForise.ORForise_Analysis.genome_Metrics.genome_Metrics",
    "OR_فوريس_OR_فوريس_اناليسيس_جينوم_ميتريكس_ريف_كومب_يتيراتيف": "ORForise.ORForise_Analysis.genome_Metrics.revCompIterative",
    "OR_فوريس_OR_فوريس_اناليسيس_جينوم_ميتريكس_مين": "ORForise.ORForise_Analysis.genome_Metrics.main",
    "OR_فوريس_اجريجات_كومبار_كومباراتور": "ORForise.Aggregate_Compare.comparator",
    "OR_فوريس_اجريجات_كومبار_مين": "ORForise.Aggregate_Compare.main",
    "OR_فوريس_انوتاتيون_كومبار_كومباراتور": "ORForise.Annotation_Compare.comparator",
    "OR_فوريس_انوتاتيون_كومبار_مين": "ORForise.Annotation_Compare.main",
    "OR_فوريس_انوتاتيون_ينتيرسيكتور_جف_وريتير": "ORForise.Annotation_Intersector.gff_writer",
    "OR_فوريس_انوتاتيون_ينتيرسيكتور_كومباراتور": "ORForise.Annotation_Intersector.comparator",
    "OR_فوريس_انوتاتيون_ينتيرسيكتور_كومبوت_ديسكوردانك": "ORForise.Annotation_Intersector.compute_discordance",
    "OR_فوريس_انوتاتيون_ينتيرسيكتور_مين": "ORForise.Annotation_Intersector.main",
    "OR_فوريس_اوكس_ست_ORF_ونديتيكتيد_ست_ORF_ونديتيكتيد_ست_ORF_ونديتيكتيد": "ORForise.Aux.StORF_Undetected.StORF_Undetected.StORF_Undetected",
    "OR_فوريس_تولس_GFF_GFF_GFF": "ORForise.Tools.GFF.GFF.GFF",
    "OR_فوريس_تولس_اوجوستوس_اوجوستوس_اوجوستوس": "ORForise.Tools.Augustus.Augustus.Augustus",
    "OR_فوريس_تولس_بالروج_بالروج_بالروج": "ORForise.Tools.Balrog.Balrog.Balrog",
    "OR_فوريس_تولس_بروديجال_بروديجال_بروديجال": "ORForise.Tools.Prodigal.Prodigal.Prodigal",
    "OR_فوريس_تولس_بروكا_بروكا_بروكا": "ORForise.Tools.Prokka.Prokka.Prokka",
    "OR_فوريس_تولس_تاب_إلى_GFF_تاب_إلى_GFF_بارس_ابريكات": "ORForise.Tools.TabToGFF.TabToGFF.parse_abricate",
    "OR_فوريس_تولس_تاب_إلى_GFF_تاب_إلى_GFF_بارس_امرفينديربلوس": "ORForise.Tools.TabToGFF.TabToGFF.parse_amrfinderplus",
    "OR_فوريس_تولس_تاب_إلى_GFF_تاب_إلى_GFF_بارس_بلاست_تاب_6": "ORForise.Tools.TabToGFF.TabToGFF.parse_blast_tab6",
    "OR_فوريس_تولس_تاب_إلى_GFF_تاب_إلى_GFF_بارس_جينيمارك": "ORForise.Tools.TabToGFF.TabToGFF.parse_genemark",
    "OR_فوريس_تولس_تاب_إلى_GFF_تاب_إلى_GFF_تاب_إلى_GFF": "ORForise.Tools.TabToGFF.TabToGFF.TabToGFF",
    "OR_فوريس_تولس_ترانس_ديكودير_ترانس_ديكودير_ترانس_ديكودير": "ORForise.Tools.TransDecoder.TransDecoder.TransDecoder",
    "OR_فوريس_تولس_جليمير3_جليمير3_جليمير_3": "ORForise.Tools.GLIMMER3.GLIMMER3.GLIMMER_3",
    "OR_فوريس_تولس_جين_مارك_HA_جين_مارك_HA_جين_مارك_HA": "ORForise.Tools.GeneMarkHA.GeneMarkHA.GeneMark_HA",
    "OR_فوريس_تولس_جين_مارك_HMM_جين_مارك_HMM_جين_مارك_HMM": "ORForise.Tools.GeneMarkHMM.GeneMarkHMM.GeneMark_HMM",
    "OR_فوريس_تولس_جين_مارك_S_2_جين_مارك_S_2_جين_مارك_S_2": "ORForise.Tools.GeneMarkS2.GeneMarkS2.GeneMarkS2",
    "OR_فوريس_تولس_جين_مارك_S_جين_مارك_S_جين_مارك_S": "ORForise.Tools.GeneMarkS.GeneMarkS.GeneMark_S",
    "OR_فوريس_تولس_جين_مارك_جين_مارك_جين_مارك": "ORForise.Tools.GeneMark.GeneMark.GeneMark",
    "OR_فوريس_تولس_ست_ORF_ريبورتير_ست_ORF_ريبورتير_ست_ORF_ريبورتير": "ORForise.Tools.StORF-Reporter.StORF-Reporter.StORF_Reporter",
    "OR_فوريس_تولس_فجينيسب_فجينيسب_فجينيسب": "ORForise.Tools.FGENESB.FGENESB.FGENESB",
    "OR_فوريس_تولس_فراج_جين_سكان_فراج_جين_سكان_فراج_جين_سكان": "ORForise.Tools.FragGeneScan.FragGeneScan.FragGeneScan",
    "OR_فوريس_تولس_ميتا_جين_انوتاتور_ميتا_جين_انوتاتور_ميتا_جين_انوتاتور": "ORForise.Tools.MetaGeneAnnotator.MetaGeneAnnotator.MetaGeneAnnotator",
    "OR_فوريس_تولس_ميتا_جين_مارك_ميتا_جين_مارك_ميتا_جين_مارك": "ORForise.Tools.MetaGeneMark.MetaGeneMark.MetaGeneMark",
    "OR_فوريس_تولس_ميتا_جين_ميتا_جين_ميتا_جين": "ORForise.Tools.MetaGene.MetaGene.MetaGene",
    "OR_فوريس_تولس_يسي_جين_يسي_جين_يسي_جين": "ORForise.Tools.EasyGene.EasyGene.EasyGene",
    "OR_فوريس_ست_OR_فوريس_كومباراتور": "ORForise.StORForise.comparator",
    "OR_فوريس_ست_OR_فوريس_مين": "ORForise.StORForise.main",
    "OR_فوريس_قائمة_تولس_مين": "ORForise.List_Tools.main",
    "OR_فوريس_كومباراتور_إيقاف_كودون_عدد": "ORForise.Comparator.stop_Codon_Count",
    "OR_فوريس_كومباراتور_بارتيال_هيت_كالك": "ORForise.Comparator.partial_Hit_Calc",
    "OR_فوريس_كومباراتور_بدء_كودون_عدد": "ORForise.Comparator.start_Codon_Count",
    "OR_فوريس_كومباراتور_بيرفيكت_ماتشيد_جينيس": "ORForise.Comparator.perfect_Matched_Genes",
    "OR_فوريس_كومباراتور_تول_كومباريسون": "ORForise.Comparator.tool_comparison",
    "OR_فوريس_كومباراتور_جينيس_ونماتشيد": "ORForise.Comparator.genes_Unmatched",
    "OR_فوريس_كومباراتور_طابق_إحصاءات": "ORForise.Comparator.match_Statistics",
    "OR_فوريس_كومباراتور_كانديدات_ORF_سيليكتيون": "ORForise.Comparator.candidate_ORF_Selection",
    "OR_فوريس_كومباراتور_كومباراتور": "ORForise.Comparator.comparator",
    "OR_فوريس_كومباراتور_كومباراتور_ريسيت": "ORForise.Comparator.comparator.reset",
    "OR_فوريس_كومباراتور_نوك_عدد": "ORForise.Comparator.nuc_Count",
    "OR_فوريس_كومباراتور_هل_داوبل_مدى": "ORForise.Comparator.is_double_range",
    "OR_فوريس_كومباراتور_ورف_ونماتشيد": "ORForise.Comparator.orf_Unmatched",
    "OR_فوريس_كونفيرت_إلى_GFF_اكتب_جف": "ORForise.Convert_To_GFF.write_gff",
    "OR_فوريس_كونفيرت_إلى_GFF_حمّل_جينوم": "ORForise.Convert_To_GFF.load_genome",
    "OR_فوريس_كونفيرت_إلى_GFF_سيتوب_تسجيل": "ORForise.Convert_To_GFF.setup_logging",
    "OR_فوريس_كونفيرت_إلى_GFF_مين": "ORForise.Convert_To_GFF.main",
    "OR_فوريس_وتيلس_جف_حمّل": "ORForise.utils.gff_load",
    "OR_فوريس_وتيلس_جلب_ريب_ميتريكس": "ORForise.utils.get_rep_metrics",
    "OR_فوريس_وتيلس_جلب_كل_ميتريكس": "ORForise.utils.get_all_metrics",
    "OR_فوريس_وتيلس_رتّب_OR_فس": "ORForise.utils.sortORFs",
    "OR_فوريس_وتيلس_رتّب_جينيس": "ORForise.utils.sortGenes",
    "OR_فوريس_وتيلس_ريف_كومب_يتيراتيف": "ORForise.utils.revCompIterative",
    "OR_فوريس_وتيلس_فاستا_حمّل": "ORForise.utils.fasta_load",
}

ORFORISE_CONSTS = {
    "OR_فوريس_GFF_ادير_MIN_كوفيراج": "ORForise.GFF_Adder.MIN_COVERAGE",
    "OR_فوريس_GFF_ادير_SHORT_ORF_طول": "ORForise.GFF_Adder.SHORT_ORF_LENGTH",
    "OR_فوريس_GFF_ادير_كلوسينج": "ORForise.GFF_Adder.CLOSING",
    "OR_فوريس_OR_فوريس_اناليسيس_جينوم_ميتريكس_MIN_كوفيراج": "ORForise.ORForise_Analysis.genome_Metrics.MIN_COVERAGE",
    "OR_فوريس_OR_فوريس_اناليسيس_جينوم_ميتريكس_SHORT_ORF_طول": "ORForise.ORForise_Analysis.genome_Metrics.SHORT_ORF_LENGTH",
    "OR_فوريس_OR_فوريس_اناليسيس_جينوم_ميتريكس_كلوسينج": "ORForise.ORForise_Analysis.genome_Metrics.CLOSING",
    "OR_فوريس_اجريجات_كومبار_MIN_كوفيراج": "ORForise.Aggregate_Compare.MIN_COVERAGE",
    "OR_فوريس_اجريجات_كومبار_SHORT_ORF_طول": "ORForise.Aggregate_Compare.SHORT_ORF_LENGTH",
    "OR_فوريس_اجريجات_كومبار_كلوسينج": "ORForise.Aggregate_Compare.CLOSING",
    "OR_فوريس_انوتاتيون_كومبار_MIN_كوفيراج": "ORForise.Annotation_Compare.MIN_COVERAGE",
    "OR_فوريس_انوتاتيون_كومبار_SHORT_ORF_طول": "ORForise.Annotation_Compare.SHORT_ORF_LENGTH",
    "OR_فوريس_انوتاتيون_كومبار_كلوسينج": "ORForise.Annotation_Compare.CLOSING",
    "OR_فوريس_انوتاتيون_ينتيرسيكتور_MIN_كوفيراج": "ORForise.Annotation_Intersector.MIN_COVERAGE",
    "OR_فوريس_انوتاتيون_ينتيرسيكتور_SHORT_ORF_طول": "ORForise.Annotation_Intersector.SHORT_ORF_LENGTH",
    "OR_فوريس_انوتاتيون_ينتيرسيكتور_كلوسينج": "ORForise.Annotation_Intersector.CLOSING",
    "OR_فوريس_ست_OR_فوريس_MIN_كوفيراج": "ORForise.StORForise.MIN_COVERAGE",
    "OR_فوريس_ست_OR_فوريس_SHORT_ORF_طول": "ORForise.StORForise.SHORT_ORF_LENGTH",
    "OR_فوريس_ست_OR_فوريس_كلوسينج": "ORForise.StORForise.CLOSING",
    "OR_فوريس_قائمة_تولس_MIN_كوفيراج": "ORForise.List_Tools.MIN_COVERAGE",
    "OR_فوريس_قائمة_تولس_SHORT_ORF_طول": "ORForise.List_Tools.SHORT_ORF_LENGTH",
    "OR_فوريس_قائمة_تولس_كلوسينج": "ORForise.List_Tools.CLOSING",
    "OR_فوريس_كومباراتور_MIN_كوفيراج": "ORForise.Comparator.MIN_COVERAGE",
    "OR_فوريس_كومباراتور_SHORT_ORF_طول": "ORForise.Comparator.SHORT_ORF_LENGTH",
    "OR_فوريس_كومباراتور_كلوسينج": "ORForise.Comparator.CLOSING",
    "OR_فوريس_كونفيرت_إلى_GFF_MIN_كوفيراج": "ORForise.Convert_To_GFF.MIN_COVERAGE",
    "OR_فوريس_كونفيرت_إلى_GFF_SHORT_ORF_طول": "ORForise.Convert_To_GFF.SHORT_ORF_LENGTH",
    "OR_فوريس_كونفيرت_إلى_GFF_كلوسينج": "ORForise.Convert_To_GFF.CLOSING",
    "OR_فوريس_وتيلس_MIN_كوفيراج": "ORForise.utils.MIN_COVERAGE",
    "OR_فوريس_وتيلس_SHORT_ORF_طول": "ORForise.utils.SHORT_ORF_LENGTH",
    "OR_فوريس_وتيلس_كلوسينج": "ORForise.utils.CLOSING",
}

IMPORT_MODULES = ['ORForise', 'ORForise.Aggregate_Compare', 'ORForise.Annotation_Compare', 'ORForise.Annotation_Intersector', 'ORForise.Aux.StORF_Undetected.StORF_Undetected', 'ORForise.Comparator', 'ORForise.Convert_To_GFF', 'ORForise.GFF_Adder', 'ORForise.List_Tools', 'ORForise.ORForise_Analysis.genome_Metrics', 'ORForise.StORForise', 'ORForise.Tools.Augustus.Augustus', 'ORForise.Tools.Balrog.Balrog', 'ORForise.Tools.EasyGene.EasyGene', 'ORForise.Tools.FGENESB.FGENESB', 'ORForise.Tools.FragGeneScan.FragGeneScan', 'ORForise.Tools.GFF.GFF', 'ORForise.Tools.GLIMMER3.GLIMMER3', 'ORForise.Tools.GeneMark.GeneMark', 'ORForise.Tools.GeneMarkHA.GeneMarkHA', 'ORForise.Tools.GeneMarkHMM.GeneMarkHMM', 'ORForise.Tools.GeneMarkS.GeneMarkS', 'ORForise.Tools.GeneMarkS2.GeneMarkS2', 'ORForise.Tools.MetaGene.MetaGene', 'ORForise.Tools.MetaGeneAnnotator.MetaGeneAnnotator', 'ORForise.Tools.MetaGeneMark.MetaGeneMark', 'ORForise.Tools.Prodigal.Prodigal', 'ORForise.Tools.Prokka.Prokka', 'ORForise.Tools.StORF-Reporter.StORF-Reporter', 'ORForise.Tools.TabToGFF.TabToGFF', 'ORForise.Tools.TransDecoder.TransDecoder', 'ORForise.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ORForise)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ORFORISE_HELP = [
    "# orforise - مكتبة ORForise للغة APL",
]

_ORFORISE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _orforise_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ORFORISE_CONSTS:
        return ORFORISE_CONSTS[word]
    if word in ORFORISE_FUNCS:
        return ORFORISE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ORFORISE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ORFORISE_TOKEN.sub(_orforise_replace, text)
