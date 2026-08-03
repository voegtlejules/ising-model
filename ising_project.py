# -*- coding: utf-8 -*-
"""
Created on Tue Mar 18 11:05:47 2025

@author: Eliott Oster & Jules Voegtlé 
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from IPython.display import HTML
from matplotlib.colors import LinearSegmentedColormap



def sigmabeta(x, beta):
    return 1 / (1 + np.exp(-2 * beta * x))



def voisins2D_carre_v2(i, N):
    voisins = []
    if i % np.sqrt(N) != np.sqrt(N)-1:
        voisins.append(i+1)
    else:
        voisins.append(int(i-np.sqrt(N)+1))
    if i % np.sqrt(N) != 0:
        voisins.append(i-1)
    else: 
        voisins.append(int(i-1+np.sqrt(N)))
    if i >= np.sqrt(N):
        voisins.append(int(i-np.sqrt(N)))
    else:
        voisins.append(int(N-(np.sqrt(N)-i)))
    if i < N-np.sqrt(N):
        voisins.append(int(i+np.sqrt(N)))
    else:
        voisins.append(int(np.sqrt(N)-(N-i)))
    return voisins

def voisins2D_triangle(i, N, diag):
    voisins = []
    if i in diag:
        if i % np.sqrt(N) != 0:
            voisins.append(i-1)
        if i < N-np.sqrt(N):
            voisins.append(int(i+np.sqrt(N)))
    else :
        if i % np.sqrt(N) != np.sqrt(N)-1:
            voisins.append(i+1)
        if i % np.sqrt(N) != 0:
            voisins.append(i-1)
        if i >= np.sqrt(N):
            voisins.append(int(i-np.sqrt(N)))
        if i < N-np.sqrt(N):
            voisins.append(int(i+np.sqrt(N)))
    return voisins

def voisins2D_carre(i, N):
    voisins = []
    if i % np.sqrt(N) != np.sqrt(N)-1:
        voisins.append(i+1)
    if i % np.sqrt(N) != 0:
        voisins.append(i-1)
    if i >= np.sqrt(N):
        voisins.append(int(i-np.sqrt(N)))
    if i < N-np.sqrt(N):
        voisins.append(int(i+np.sqrt(N)))
    return voisins 

def modeleising(N, M, J, h, beta):
    w = np.random.choice([-1, 1], size=N)

    for m in range(M):

        k = np.random.randint(0, N)

        voisins = voisins2D_carre_v2(k, N)
        sum_voisins = 0
        for i in voisins:
            sum_voisins += w[i]

        sum = J * sum_voisins + h

        prob = sigmabeta(sum, beta)

        U = np.random.uniform(0, 1)

        if U <= prob:
            w[k] = 1
        else:
            w[k] = -1

    return w

def modeleising_frontiere(N, M, J, h, beta):
    w = np.random.choice([-1, 1], size=N)
    for r in range(0,int(np.sqrt(N))):
        w[r*int(np.sqrt(N))+int(np.sqrt(N)/2)]=0
    
        
    for m in range(M):

        k = np.random.randint(0, N)
        if w[k]!=0: 
            voisins = voisins2D_carre(k, N)
            sum_voisins = 0
            for i in voisins:
                sum_voisins += w[i]
    
            sum = 2 * J * sum_voisins + h
    
            prob = sigmabeta(sum, beta)
    
            U = np.random.uniform(0, 1)
    
            if U <= prob:
                w[k] = 1
            else:
                w[k] = -1

    return w

def modeleising_dopage(N, M, J, h, beta):
    w = np.random.choice([-1, 1], size=N)
    i=0
    for r in range(0,int(np.sqrt(N)/2)):
        w[r+int(np.sqrt(N))*i]=0
        w[r+1+int(np.sqrt(N))*i]=0
        i+=1
        
        
    for r in range(int(np.sqrt(N)/2),int(np.sqrt(N))):
        w[r*int(np.sqrt(N))+int(np.sqrt(N)/1.2)]=0
    
        
    for m in range(M):

        k = np.random.randint(0, N)
        if w[k]!=0: 
            voisins = voisins2D_carre(k, N)
            sum_voisins = 0
            for i in voisins:
                sum_voisins += w[i]
    
            sum = 2 * J * sum_voisins + h
    
            prob = sigmabeta(sum, beta)
    
            U = np.random.uniform(0, 1)
    
            if U <= prob:
                w[k] = 1
            else:
                w[k] = -1

    return w

def modeleising_alea(N, M, J, h, beta):
    w = np.random.choice([-1, 1], size=N)
    
    for i in range(90):
        k=np.random.randint(1,900)
        w[k]=0
        
    for m in range(M):

        k = np.random.randint(0, N)
        if w[k]!=0: 
            voisins = voisins2D_carre(k, N)
            sum_voisins = 0
            for i in voisins:
                sum_voisins += w[i]
    
            sum = 2 * J * sum_voisins + h
    
            prob = sigmabeta(sum, beta)
    
            U = np.random.uniform(0, 1)
    
            if U <= prob:
                w[k] = 1
            else:
                w[k] = -1

    return w

def modeleising_triangle(N, M, J, h, beta):
    diag=[]
    for k in range(0,int(np.sqrt(N))):
      diag.append(int(k*np.sqrt(N)+k))
      
    w = np.random.choice([-1, 1], size=N)
    a=1
    print(diag)
    for k in diag:
        for i in range(k+1,int((a*np.sqrt(N)))):
            w[i]=0;
        a+=1

    for m in range(M):

        k = np.random.randint(0, N)
        if w[k]!=0:
            voisins = voisins2D_triangle(k, N, diag)
            sum_voisins = 0
            for i in voisins:
                sum_voisins += w[i]
    
            sum = 2 * J * sum_voisins + h
    
            prob = sigmabeta(sum, beta)
    
            U = np.random.uniform(0, 1)
    
            if U <= prob:
                w[k] = 1
            else:
                w[k] = -1
        else: 
            m=m-1

    return w

def affichage(fonc,N,M,J,h,beta):
    W=fonc(N,M,J,h,beta)
    w=np.reshape(W, (int(np.sqrt(N)),int(np.sqrt(N))))
    plt.imshow(w)
    plt.colorbar(label="Valeurs")
    print(magnetisation(W),energie(W,J,h))
    
def magnetisation(W):
    sum=0
    for i in W:
        sum+=i;
    return sum

def energie(W,J,h):
    W=W.reshape(-1)
    sum=0
    for i in range(0,len(W)-1):
        voisin=voisins2D_carre(i,len(W))
        sum2=0
        for j in voisin:
            sum2+=W[i]*W[j]
        sum+=-J*sum2
    return(sum-h*magnetisation(W))

def Moy_magn(N,beta):
    liste=[]
    for i in range(1,N):
        W=modeleising(900, 50000, 1, 0, beta)
        liste.append(magnetisation(W))
    val1=np.mean(liste)
    val2=np.var(liste)
    print(f"{val1:.2e}, {val2:.2e}")
    
def Moy_energie(N,beta,J,h):
    liste=[]
    for i in range(1,N):
        W=modeleising_dopage(900, 20000, 1, 0, beta)
        liste.append(energie(W,J,h))
    val1=np.mean(liste)
    val2=np.var(liste)
    print(f"{val1:.2e}, {val2:.2e}")


affichage(modeleising,900,100000,1,0,1000)



