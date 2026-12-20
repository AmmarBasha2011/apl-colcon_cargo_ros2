"""مولّد تلقائياً — مكتبة colcon_cargo_ros2 لـ APL.

مكتبة colcon_cargo_ros2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية colcon_cargo_ros2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLCON_CARGO_ROS2_FUNCS = {
    "كولكون_كارجو_روز٢_باكاج_اوجمينتاتيون_روست_بيندينج_اوجمينتاتيون": "colcon_cargo_ros2.package_augmentation.RustBindingAugmentation",
    "كولكون_كارجو_روز٢_باكاج_اوجمينتاتيون_روست_بيندينج_اوجمينتاتيون_اوجمينت_باكاجيس": "colcon_cargo_ros2.package_augmentation.RustBindingAugmentation.augment_packages",
    "كولكون_كارجو_روز٢_تاسك_امينت_كارجو_بويلد_امينت_كارجو_بويلد_تاسك": "colcon_cargo_ros2.task.ament_cargo.build.AmentCargoBuildTask",
    "كولكون_كارجو_روز٢_تاسك_امينت_كارجو_بويلد_امينت_كارجو_بويلد_تاسك_أضف_ارجومينتس": "colcon_cargo_ros2.task.ament_cargo.build.AmentCargoBuildTask.add_arguments",
    "كولكون_كارجو_روز٢_تاسك_امينت_كارجو_بويلد_امينت_كارجو_بويلد_تاسك_بويلد": "colcon_cargo_ros2.task.ament_cargo.build.AmentCargoBuildTask.build",
    "كولكون_كارجو_روز٢_تاسك_امينت_كارجو_بويلد_بيثون_باكاج_فيرسيون": "colcon_cargo_ros2.task.ament_cargo.build.python_package_version",
    "كولكون_كارجو_روز٢_تاسك_امينت_كارجو_بويلد_تشيك_فيرسيون_سكيو": "colcon_cargo_ros2.task.ament_cargo.build.check_version_skew",
    "كولكون_كارجو_روز٢_تاسك_امينت_كارجو_بويلد_جد_كارجو_يكسيكوتابل": "colcon_cargo_ros2.task.ament_cargo.build.find_cargo_executable",
    "كولكون_كارجو_روز٢_تاسك_امينت_كارجو_بويلد_ديتيكت_كارجو_تارجيت": "colcon_cargo_ros2.task.ament_cargo.build.detect_cargo_target",
    "كولكون_كارجو_روز٢_تاسك_امينت_كارجو_بويلد_ديتيكت_كارجو_فيتوريس": "colcon_cargo_ros2.task.ament_cargo.build.detect_cargo_features",
    "كولكون_كارجو_روز٢_دوكتور_مين": "colcon_cargo_ros2.doctor.main",
    "كولكون_كارجو_روز٢_كارجو_روس_2_بي_جينيرات_بيندينجس": "colcon_cargo_ros2.cargo_ros2_py.generate_bindings",
    "كولكون_كارجو_روز٢_كارجو_روس_2_بي_دوكتور": "colcon_cargo_ros2.cargo_ros2_py.doctor",
    "كولكون_كارجو_روز٢_كارجو_روس_2_بي_كلين_بيندينجس": "colcon_cargo_ros2.cargo_ros2_py.clean_bindings",
    "كولكون_كارجو_روز٢_كارجو_روس_2_بي_ينستال_إلى_امينت": "colcon_cargo_ros2.cargo_ros2_py.install_to_ament",
    "كولكون_كارجو_روز٢_كلي_مين": "colcon_cargo_ros2.cli.main",
    "كولكون_كارجو_روز٢_وركسباك_بيندجين_جينيرات_وركسباك_بيندينجس": "colcon_cargo_ros2.workspace_bindgen.generate_workspace_bindings",
    "كولكون_كارجو_روز٢_وركسباك_بيندجين_كارجو_تومل_خطأ": "colcon_cargo_ros2.workspace_bindgen.CargoTomlError",
    "كولكون_كارجو_روز٢_وركسباك_بيندجين_هل_ميرجيد_ينستال": "colcon_cargo_ros2.workspace_bindgen.is_merged_install",
    "كولكون_كارجو_روز٢_وركسباك_بيندجين_وركسباك_بيندينج_جينيراتور": "colcon_cargo_ros2.workspace_bindgen.WorkspaceBindingGenerator",
    "كولكون_كارجو_روز٢_وركسباك_بيندجين_وركسباك_بيندينج_جينيراتور_تري_اكوير_قفل": "colcon_cargo_ros2.workspace_bindgen.WorkspaceBindingGenerator.try_acquire_lock",
    "كولكون_كارجو_روز٢_وركسباك_بيندجين_وركسباك_بيندينج_جينيراتور_جينيرات_كل_بيندينجس": "colcon_cargo_ros2.workspace_bindgen.WorkspaceBindingGenerator.generate_all_bindings",
    "كولكون_كارجو_روز٢_وركسباك_بيندجين_وركسباك_بيندينج_جينيراتور_ريليس_قفل": "colcon_cargo_ros2.workspace_bindgen.WorkspaceBindingGenerator.release_lock",
    "كولكون_كارجو_روز٢_وركسباك_بيندجين_ينستال_لياوت": "colcon_cargo_ros2.workspace_bindgen.install_layout",
}

COLCON_CARGO_ROS2_CONSTS = {
    "كولكون_كارجو_روز٢_باكاج_اوجمينتاتيون_روست_بيندينج_اوجمينتاتيون_بريوريتي": "colcon_cargo_ros2.package_augmentation.RustBindingAugmentation.PRIORITY",
    "كولكون_كارجو_روز٢_وركسباك_بيندجين_STAMP_فيلينام": "colcon_cargo_ros2.workspace_bindgen.STAMP_FILENAME",
    "كولكون_كارجو_روز٢_وركسباك_بيندجين_مانيفيست_فيلينام": "colcon_cargo_ros2.workspace_bindgen.MANIFEST_FILENAME",
}

IMPORT_MODULES = ['colcon_cargo_ros2', 'colcon_cargo_ros2.cargo_ros2_py', 'colcon_cargo_ros2.cli', 'colcon_cargo_ros2.doctor', 'colcon_cargo_ros2.package_augmentation', 'colcon_cargo_ros2.task.ament_cargo.build', 'colcon_cargo_ros2.workspace_bindgen']
IMPORT_CHECK = r"(?<![\w.])(?:colcon_cargo_ros2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLCON_CARGO_ROS2_HELP = [
    "# colcon_cargo_ros2 - مكتبة colcon_cargo_ros2 للغة APL",
]

_COLCON_CARGO_ROS2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _colcon_cargo_ros2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLCON_CARGO_ROS2_CONSTS:
        return COLCON_CARGO_ROS2_CONSTS[word]
    if word in COLCON_CARGO_ROS2_FUNCS:
        return COLCON_CARGO_ROS2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLCON_CARGO_ROS2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLCON_CARGO_ROS2_TOKEN.sub(_colcon_cargo_ros2_replace, text)
