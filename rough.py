def cost_function(X,Y,w,b):
    """returns the cost function for given 
    datasets for univariate or multi linear regression
        X (ndarray)
        Y (ndarray)
    Parameters
        w (scalar/vector) 
        b (scalar)"""

    m = X.shape[0]  #no of training examples
    Y_tmp = Y
    if (np.ndim(w)==0):     #to convert scalar w to vector
        W = np.array([w])
    else :
        W = w.T             #create vector w to column vector
        Y_tmp = Y.T
    f_wb = np.dot(X,W)+b    #vectorized way to generate y_hat values(f_wb is a array)


    if (np.ndim(X) > 1):  
        Y.reshape()