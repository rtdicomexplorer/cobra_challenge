
import numpy as np

def project_3d_to_detector(P, points):
    """
    Project 3D points onto a detector using a 3x4
    projective matrix.

    Parameters
    ----------
    P : ndarray, shape (3, 4)
        Projection matrix.

    points : ndarray, shape (N, 3)
        3D coordinates.

    Returns
    -------
    detector_coordinates : ndarray, shape (N, 2)
        Homogeneous-divided detector coordinates.
    """

    points = np.asarray(points, dtype=np.float64)

    # Convert to homogeneous coordinates.
    points_h = np.column_stack([
        points,
        np.ones(len(points))
    ])

    # Apply projection matrix.
    projected = (P @ points_h.T).T

    # Perspective division.
    denominator = projected[:, 2]

    coordinates = projected[:, :2] / denominator[:, None]

    return coordinates


    # Test projection of three points.
    test_points = np.array([
        [0, 0, 0],
        [10, 0, 0],
        [0, 10, 0]
    ], dtype=np.float64)

    detector_points = project_3d_to_detector(
        matrices[2],
        test_points
    )

    for point, detector in zip(test_points, detector_points):

        print(
            f"3D point {point} -> "
            f"Detector coordinates {detector}"
        )
