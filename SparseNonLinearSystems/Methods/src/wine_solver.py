import numpy as np
import scipy.sparse as spi


def buildSystem(mesh,kWood=0.2,t=0.03,V00=0.05,P00=101.0e3,T00=20.0,Tfloor=10.0):
	W = 1.0
	
	# Air properties
	Rg = 287.0
	mu = 1.81e-5
	kAir = 3.003e-2
	rho = P00/(Rg*(T00+273.15))
	
	# Convection approximation data
	n  = 0.56
	C  = 0.56
	Pr = 0.70
	m0 = np.array([0.675,0.848,0.966,1.040])
	m = np.ones(mesh.Xw.size)
	m[:min(m0.size,m.shape[0])] = m0[:m.shape[0]]
	
	N = mesh.wine.size+mesh.rack.size
	A = spi.dok_array((N,N))
	b = np.zeros(N)
	
	Ac = 5*t*t
	As = np.pi*mesh.D**2/4*W
	# Rack feet
	for (i,x) in enumerate(mesh.Xr):
		L = mesh.Yr[0]
		R = L/(Ac*kWood)
		
		I = mesh.rack[i,0]
		
		A[I,I] += -1/R
		b[I] += -1/R*Tfloor
	# Bottle struts
	for (i,xw) in enumerate(mesh.Xw):
		for (j,yw) in enumerate(mesh.Yw):
			dx = xw-mesh.Xr[i]
			dy = yw-mesh.Yr[j]
			L = np.sqrt(dx**2+dy**2)-mesh.D/2
			R = L/(Ac*kWood)
			
			I = mesh.wine[i,j]
			J = mesh.rack[i,j]
			
			A[I,I] += -1/R
			A[J,J] += -1/R
			A[I,J] +=  1/R
			A[J,I] +=  1/R
			
			dx = xw-mesh.Xr[i+1]
			dy = yw-mesh.Yr[j]
			L = np.sqrt(dx**2+dy**2)-mesh.D/2
			R = L/(Ac*kWood)
			
			I = mesh.wine[i,j]
			J = mesh.rack[i+1,j]
			
			A[I,I] += -1/R
			A[J,J] += -1/R
			A[I,J] +=  1/R
			A[J,I] +=  1/R
	# Bottles
	for (i,x) in enumerate(mesh.Xw):
		for (j,y) in enumerate(mesh.Yw):
			xi = y/mesh.Yw.max()
			V  = V00*np.sqrt(xi)
			Re = rho*V*mesh.D/mu
			Nu = m[i]*C*Re**n*Pr**(1/3)
			h  = kAir*Nu/mesh.D
			R  = 1/(As*h)
			
			I = mesh.wine[i,j]
			
			A[I,I] += -1/R
			b[I] += -1/R*T00
	# Rack connectors (horizontal)
	for i in range(mesh.Xr.size-1):
		for j in range(mesh.Yr.size):
			L = mesh.Xr[i+1]-mesh.Xr[i]
			R = L/(Ac*kWood)
			
			I = mesh.rack[i,j]
			J = mesh.rack[i+1,j]
			
			A[I,I] += -1/R
			A[J,J] += -1/R
			A[I,J] +=  1/R
			A[J,I] +=  1/R
	# Rack connectors (vertical)
	for i in range(mesh.Xr.size):
		for j in range(mesh.Yr.size-1):
			L = mesh.Yr[j+1]-mesh.Yr[j]
			R = L/(Ac*kWood)
			
			I = mesh.rack[i,j]
			J = mesh.rack[i,j+1]
			
			A[I,I] += -1/R
			A[J,J] += -1/R
			A[I,J] +=  1/R
			A[J,I] +=  1/R
			
	return A,b
