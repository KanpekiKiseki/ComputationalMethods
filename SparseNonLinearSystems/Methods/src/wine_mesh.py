import numpy as np
from types import SimpleNamespace


def buildMesh(Nx=3,Ny=3,dx=0.2,dy=0.2,D=0.15):
	mesh = SimpleNamespace()
	
	mesh.dx = dx
	mesh.dy = dy
	mesh.D = D
	
	mesh.Xw = dx*np.arange(Nx)+dx/2
	mesh.Yw = dy*np.arange(Ny)+dy
	
	mesh.Xr = dx*np.arange(Nx+1)
	mesh.Yr = dy*np.arange(Ny+1)+dy/2
	
	mesh.wine = np.arange(Nx*Ny).reshape((Nx,Ny))
	mesh.rack = np.arange((Nx+1)*(Ny+1)).reshape((Nx+1,Ny+1))+mesh.wine.max()+1
	
	return mesh
