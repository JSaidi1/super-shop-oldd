import fnmatch
import os
from pathlib import Path
import zipfile
import tomllib


# =================================================================================================================
#                                                   CONFIG.                            
# =================================================================================================================
ROOT_DIR_PATH = Path(os.getcwd()) # current workin dir (super-shop)
# print("ROOT_DIR_PATH:", ROOT_DIR_PATH)
BUILD_DIR_PATH = Path(os.path.join(str(ROOT_DIR_PATH), 'dist')) # build folder (/dist)
# print("BUILD_DIR_PATH:", BUILD_DIR_PATH)

# =================================================================================================================
#                                                  FUNCTIONS                            
# =================================================================================================================
def menu():
    return"""
          ==========================================================================
          Available actions: 
          1. Create project build 
          ==========================================================================
          """
def get_version_from_pyproject(pyproject_path: Path) -> str:
    """Read version from pyproject.toml"""
    #pyproject = toml.load(pyproject_path)
    # Load the pyproject.toml file
    with open(pyproject_path, "rb") as f:
        pyproject = tomllib.load(f)

    return pyproject["project"]["version"]

def write_version_file(version: str, package_path: Path) -> None:
    """Write __version__.py into the package"""
    version_file = package_path / "__version__.py"
    version_file.write_text(f'__version__ = "{version}"\n')
    #print(f"Written version {version} to {version_file}")

def build_super_shop_zip(versioned_root: bool = True, exclude_patterns=None) -> Path:
    """
    Build a versioned ZIP of the super_shop package.

    Args:
        versioned_root (bool): 
            If True, inside the ZIP the structure will be:
              super_shop-{version}/super_shop/…
            If False:
              super_shop/…
        exclude_patterns (list[str]): Glob patterns of files to exclude.

    Returns:
        Path: Path to the created ZIP file
    """
    if exclude_patterns is None:
        exclude_patterns = ["__pycache__", "*.pyc", "*.pyo", ".DS_Store", "tempCodeRunnerFile.py"]

    project_root = ROOT_DIR_PATH
    pyproject_path = Path(os.path.join(str(project_root), 'pyproject.toml')) 
    version = get_version_from_pyproject(pyproject_path)
    src_package =  Path(os.path.join(str(project_root), 'src', 'super_shop'))
    main_py = Path(os.path.join(str(project_root), 'src', 'main.py')) # locate main inside src/

    # Ensure version file is up to date
    write_version_file(version, src_package)

    dist_dir =  Path(os.path.join(str(project_root), "dist"))
    dist_dir.mkdir(exist_ok=True)

    zip_name = f"super_shop-{version}.zip"
    zip_path = Path(os.path.join(str(dist_dir), str(zip_name)))
    if zip_path.exists():
        zip_path.unlink()

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        # --- Add the main.py file (at root inside ZIP)
        if main_py.exists():
            zipf.write(main_py, "main.py")
        else:
            print("Warning: main.py not found in src/ — skipping")
        # --- Now add everything in super_shop/
        for file in src_package.rglob("*"):
            if not file.is_file():
                continue

            # Apply exclude patterns
            skip = False
            for pattern in exclude_patterns:
                if fnmatch.fnmatch(file.name, pattern) or pattern in file.parts:
                    skip = True
                    break
            if skip:
                continue

            # Build the archive name based on versioned_root
            # **Always** use super_shop/ at the root inside the ZIP
            arcname = file.relative_to(project_root / "src")
            # neested:
            # if versioned_root:
            #     arcname = Path(f"super_shop-{version}") / file.relative_to(project_root / "src")
            # else:
            #     arcname = file.relative_to(project_root / "src")

            zipf.write(file, arcname)

    print(f"Built ZIP: {zip_path}")
    return zip_path


def execute_operations():
    while(1):
        print(menu())
        choosen_action = input("Choose action to execute (1 or 2 or ... or 'q' to exit: ")

        if choosen_action == "q":
            print("\nYou choose to exit. Bye, see you!")
            break
        elif choosen_action == "1":
            print("\nYou chose: 1. Create project build")
            build_super_shop_zip()
            break
        else:
            print(f"\nError: choice not valid (or not exists yet): '{choosen_action}'")    
# =================================================================================================================
#                                                   MAIN                            
# =================================================================================================================
def main():
    execute_operations()




if __name__ == "__main__":
    main()