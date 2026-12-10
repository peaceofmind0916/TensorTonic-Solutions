import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    array_cov= np.array(X)
    #calculating the mean in here
    mean= np.mean(array_cov,axis=0)
    #matrix ko centred krenege
    array_centre= X-mean
    answer= ((array_centre.T)@array_centre)/(array_cov.shape[0]-1)
    return answer
    pass