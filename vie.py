import numpy
import os
import time

frame = numpy.array([[0, 0, 0, 0, 0, 0, 0],
					 [0, 0, 0, 0, 0, 0, 0],
					 [0, 0, 0, 0, 0, 0, 0],
					 [0, 0, 1, 1, 1, 0, 0],
					 [0, 0, 0, 0, 0, 0, 0],
					 [0, 0, 0, 0, 0, 0, 0],
					 [0, 0, 0, 0, 0, 0, 0]])

def compute_number_of_neighbors(paded_frame, index_row, index_column):
	# 3x3
	
	neighbors = paded_frame[index_row-1:index_row+2, index_column-1:index_column+2]
	
	# la valeur de la cellule
	
	number_of_neighbors = numpy.sum(neighbors) - paded_frame[index_row, index_column]
	

	return number_of_neighbors


def compute_next_frame(frame):
	# Étape 1
	
	paded_frame = numpy.pad(frame, 1, mode="constant")
	
	new_frame = frame.copy()

	# Étape 2
	
	for i in range(1, paded_frame.shape[0] - 1):
		for j in range(1, paded_frame.shape[1] - 1):

			# Étape 3 : nombre de voisins
			n = compute_number_of_neighbors(paded_frame, i, j)

			# Étape 4 : les règles
			if paded_frame[i, j] == 1:  # cell vivante
				if n < 2 or n > 3:
					new_frame[i-1, j-1] = 0  # die
			else:  # dead cell
				if n == 3:
					new_frame[i-1, j-1] = 1  # retoure a la vie

	return new_frame


# boucle infinie

while True:
	os.system("cls" if os.name == "nt" else "clear")
	print(frame)
	
	time.sleep(1)
	frame = compute_next_frame(frame)
