# horizontal case
This case, tested on openfoam v2406, aims to check horizontal homogeneity of several fields, for a 2D horizontal domain.

# Workflow
- cd to the OpenFOAM "horizontal" case 
- execute the "Allrun" script (./Allrun), this will create folders for simulation timesteps and VTK format
- view results via paraview (optional)
- run: jupyter notebook
- go to "notebook" folder, using the navigator interface
- execute the notebook "horizontal_homogeneity.ipynb"
- figures are stored in "notebook/figures" folder
- execute the "Allclean" script to clean the case, if needed


