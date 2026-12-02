import math

import KratosMultiphysics
import KratosMultiphysics.KratosUnittest as KratosUnittest

class TestExactIntegration(KratosUnittest.TestCase):

    def setUp(self):
        pass

    # Test exact integration in 2D
    # LINE
    def test_line_exact_integration_1(self):
        current_model = KratosMultiphysics.Model()

        model_part = current_model.CreateModelPart("Main")
        model_part.SetBufferSize(3)
        model_part.AddProperties(KratosMultiphysics.Properties(1))
        model_part.AddNodalSolutionStepVariable(KratosMultiphysics.NORMAL)

        normal = KratosMultiphysics.Vector(3)

        # Line 1
        model_part.CreateNewNode(1, 0.00, 0.00, 0.00)
        model_part.CreateNewNode(2, 1.00, 0.00, 0.00)

        cond1 = model_part.CreateNewCondition("LineCondition2D2N", 1, [1, 2], model_part.GetProperties()[1])
        normal = cond1.GetGeometry().UnitNormal()
        cond1.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(1).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(2).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        # Creating the utility:
        exact_integration = KratosMultiphysics.ExactMortarIntegrationUtility2D2N(2)

        # Line 2
        model_part.CreateNewNode(3, 0.00, 0.001, 0.00)
        model_part.CreateNewNode(4, 1.00, 0.001, 0.00)

        cond2 = model_part.CreateNewCondition("LineCondition2D2N", 2, [3, 4], model_part.GetProperties()[1])
        normal = cond2.GetGeometry().UnitNormal()
        cond2.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(3).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(4).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        matrix_solution = KratosMultiphysics.Matrix()

        solution = exact_integration.TestGetExactIntegration(cond1, cond2, matrix_solution)

        # Debug
        #if solution:
            #print("Integration accomplished", matrix_solution)

        self.assertTrue(solution)
        self.assertAlmostEqual(matrix_solution[0, 0], -0.57735026918963)
        self.assertAlmostEqual(matrix_solution[0, 1], 1.0)
        self.assertAlmostEqual(matrix_solution[1, 0],  0.57735026918963)
        self.assertAlmostEqual(matrix_solution[1, 1], 1.0)

    def test_line_exact_integration_2(self):
        current_model = KratosMultiphysics.Model()

        model_part = current_model.CreateModelPart("Main")
        model_part.SetBufferSize(3)
        model_part.AddProperties(KratosMultiphysics.Properties(1))
        model_part.AddNodalSolutionStepVariable(KratosMultiphysics.NORMAL)

        normal = KratosMultiphysics.Vector(3)

        # Line 1
        model_part.CreateNewNode(1, 0.00, 0.00, 0.00)
        model_part.CreateNewNode(2, 1.00, 0.00, 0.00)

        cond1 = model_part.CreateNewCondition("LineCondition2D2N", 1, [1, 2], model_part.GetProperties()[1])
        normal = cond1.GetGeometry().UnitNormal()
        cond1.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(1).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(2).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        # Creating the utility:
        exact_integration = KratosMultiphysics.ExactMortarIntegrationUtility2D2N(2)

        # Line 2
        model_part.CreateNewNode(3, 0.50, 0.001, 0.00)
        model_part.CreateNewNode(4, 1.50, 0.001, 0.00)

        cond2 = model_part.CreateNewCondition("LineCondition2D2N", 2, [3, 4], model_part.GetProperties()[1])
        normal = cond2.GetGeometry().UnitNormal()
        cond2.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(3).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(4).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        matrix_solution = KratosMultiphysics.Matrix()

        solution = exact_integration.TestGetExactIntegration(cond1, cond2, matrix_solution)

        # Debug
        #if solution:
            #print("Integration accomplished", matrix_solution)

        self.assertTrue(solution)
        self.assertAlmostEqual(matrix_solution[0, 0], 0.21132486540517492)
        self.assertAlmostEqual(matrix_solution[0, 1], 0.5)
        self.assertAlmostEqual(matrix_solution[1, 0], 0.7886751345947951)
        self.assertAlmostEqual(matrix_solution[1, 1], 0.5)

    def test_line_exact_integration_3(self):
        current_model = KratosMultiphysics.Model()

        model_part = current_model.CreateModelPart("Main")
        model_part.SetBufferSize(3)
        model_part.AddProperties(KratosMultiphysics.Properties(1))
        model_part.AddNodalSolutionStepVariable(KratosMultiphysics.NORMAL)

        normal = KratosMultiphysics.Vector(3)

        # Line 1
        model_part.CreateNewNode(1, 0.00, -0.5, 0.00)
        model_part.CreateNewNode(2, 1.00,  0.5, 0.00)

        cond1 = model_part.CreateNewCondition("LineCondition2D2N", 1, [1, 2], model_part.GetProperties()[1])

        normal = cond1.GetGeometry().UnitNormal()
        cond1.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(1).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(2).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        # Creating the utility:
        exact_integration = KratosMultiphysics.ExactMortarIntegrationUtility2D2N(2)

        # Line 2
        model_part.CreateNewNode(3, 0.0, 0.5, 0.00)
        model_part.CreateNewNode(4, 1.0, 0.5, 0.00)

        cond2 = model_part.CreateNewCondition("LineCondition2D2N", 2, [3, 4], model_part.GetProperties()[1])

        normal = cond2.GetGeometry().UnitNormal()
        cond2.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(3).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(4).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        matrix_solution = KratosMultiphysics.Matrix()

        solution = exact_integration.TestGetExactIntegration(cond1, cond2, matrix_solution)

        # Debug
        #if solution:
            #print("Integration accomplished", matrix_solution)

        self.assertTrue(solution)
        self.assertAlmostEqual(matrix_solution[0, 0], 0.21132486540517847)
        self.assertAlmostEqual(matrix_solution[1, 0], 0.7886751345948)
        self.assertAlmostEqual(matrix_solution[0, 1], 1.0 / (2.0**0.5))
        self.assertAlmostEqual(matrix_solution[1, 1], 1.0 / (2.0**0.5))

    # Test exact integration in 3D
    # TRIANGLE
    def _test_triangle_exact_integration_1(self, use_delaunator = False):
        current_model = KratosMultiphysics.Model()

        model_part = current_model.CreateModelPart("Main")
        model_part.SetBufferSize(3)
        model_part.AddProperties(KratosMultiphysics.Properties(1))
        model_part.AddNodalSolutionStepVariable(KratosMultiphysics.NORMAL)

        normal = KratosMultiphysics.Vector(3)

        # Triangle 1
        model_part.CreateNewNode(1, 0.00, 0.00, 0.00)
        model_part.CreateNewNode(2, 1.00, 0.00, 0.00)
        model_part.CreateNewNode(3, 0.00, 1.00, 0.00)

        cond1 = model_part.CreateNewCondition("SurfaceCondition3D3N", 1, [1, 2, 3], model_part.GetProperties()[1])
        normal = cond1.GetGeometry().UnitNormal()
        cond1.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(1).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(2).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(3).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        # Creating the utility:
        exact_integration = KratosMultiphysics.ExactMortarIntegrationUtility3D3N(2,1.0e6, 0, 1.0, use_delaunator)

        # Triangle 2
        normal[2] = -1.0
        model_part.CreateNewNode(4, 0.00, 0.00, 0.01)
        model_part.CreateNewNode(5, 1.00, 0.00, 0.01)
        model_part.CreateNewNode(6, 0.00, 1.00, 0.01)

        cond2 = model_part.CreateNewCondition("SurfaceCondition3D3N", 2, [4, 5, 6], model_part.GetProperties()[1])
        normal = cond2.GetGeometry().UnitNormal()
        cond2.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(4).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(5).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(6).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        matrix_solution = KratosMultiphysics.Matrix()
        solution = exact_integration.TestGetExactIntegration(cond1, cond2, matrix_solution)

        ## Debug
        #exact_integration.TestIODebug(model_part, "GiD")
        ##exact_integration.TestIODebug(model_part, "VTK")
        #if solution:
            #print("Integration accomplished", matrix_solution)

        self.assertTrue(solution)
        self.assertAlmostEqual(matrix_solution[0, 0], 1.0 / 6.0)
        self.assertAlmostEqual(matrix_solution[0, 1], 1.0 / 6.0)
        self.assertAlmostEqual(matrix_solution[0, 2], 1.0 / 6.0)
        self.assertAlmostEqual(matrix_solution[1, 0], 4.0 / 6.0)
        self.assertAlmostEqual(matrix_solution[1, 1], 1.0 / 6.0)
        self.assertAlmostEqual(matrix_solution[1, 2], 1.0 / 6.0)
        self.assertAlmostEqual(matrix_solution[2, 0], 1.0 / 6.0)
        self.assertAlmostEqual(matrix_solution[2, 1], 4.0 / 6.0)
        self.assertAlmostEqual(matrix_solution[2, 2], 1.0 / 6.0)

    def test_triangle_exact_integration_1(self):
        self._test_triangle_exact_integration_1(False)

    def test_triangle_exact_integration_1_delanautor(self):
        self._test_triangle_exact_integration_1(True)

    def _test_triangle_exact_integration_2(self, use_delaunator = False):
        current_model = KratosMultiphysics.Model()

        model_part = current_model.CreateModelPart("Main")
        model_part.SetBufferSize(3)
        model_part.AddProperties(KratosMultiphysics.Properties(1))
        model_part.AddNodalSolutionStepVariable(KratosMultiphysics.NORMAL)

        normal = KratosMultiphysics.Vector(3)

        # Triangle 1
        model_part.CreateNewNode(1, 0.00, 0.00, 0.00)
        model_part.CreateNewNode(2, 1.00, 0.00, 0.00)
        model_part.CreateNewNode(3, 0.00, 1.00, 0.00)

        cond1 = model_part.CreateNewCondition("SurfaceCondition3D3N", 1, [1, 2, 3], model_part.GetProperties()[1])
        normal = cond1.GetGeometry().UnitNormal()
        cond1.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(1).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(2).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(3).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        # Creating the utility:
        exact_integration = KratosMultiphysics.ExactMortarIntegrationUtility3D3N(2,1.0e6, 0, 1.0, use_delaunator)

        # Triangle 2
        model_part.CreateNewNode(4, 0.00, 0.00, 0.01)
        model_part.CreateNewNode(5, 1.00, 0.00, 0.01)
        model_part.CreateNewNode(6, 1.00, 1.00, 0.01)

        cond2 = model_part.CreateNewCondition("SurfaceCondition3D3N", 2, [4, 5, 6], model_part.GetProperties()[1])
        normal = cond2.GetGeometry().UnitNormal()
        cond2.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(4).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(5).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(6).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        solution = exact_integration.TestGetExactAreaIntegration(cond1, cond2)
        self.assertAlmostEqual(solution, 0.25)

    def test_triangle_exact_integration_2(self):
        self._test_triangle_exact_integration_2(False)

    def test_triangle_exact_integration_2_delanautor(self):
        self._test_triangle_exact_integration_2(True)

    def _test_triangle_exact_integration_3(self, use_delaunator = False):
        current_model = KratosMultiphysics.Model()

        model_part = current_model.CreateModelPart("Main")
        model_part.SetBufferSize(3)
        model_part.AddProperties(KratosMultiphysics.Properties(1))
        model_part.AddNodalSolutionStepVariable(KratosMultiphysics.NORMAL)

        normal = KratosMultiphysics.Vector(3)

        # Triangle 1 and 2
        model_part.CreateNewNode(1, 0.00, 0.00, 0.00)
        model_part.CreateNewNode(2, 1.00, 0.00, 0.00)
        model_part.CreateNewNode(3, 0.00, 1.00, 0.00)
        model_part.CreateNewNode(4, 1.00, 1.00, 0.00)

        cond1 = model_part.CreateNewCondition("SurfaceCondition3D3N", 1, [1, 2, 3], model_part.GetProperties()[1])
        cond2 = model_part.CreateNewCondition("SurfaceCondition3D3N", 2, [2, 4, 3], model_part.GetProperties()[1])
        normal = cond1.GetGeometry().UnitNormal()
        cond1.SetValue(KratosMultiphysics.NORMAL, normal)
        cond2.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(1).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(2).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(3).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(4).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        # Creating the utility:
        exact_integration = KratosMultiphysics.ExactMortarIntegrationUtility3D3N(2,1.0e6, 0, 1.0, use_delaunator)

        # Triangle 3 and 4
        model_part.CreateNewNode(5, 0.00, 0.00, 0.01)
        model_part.CreateNewNode(6, 1.00, 0.00, 0.01)
        model_part.CreateNewNode(7, 0.00, 1.00, 0.01)
        model_part.CreateNewNode(8, 1.00, 1.00, 0.01)

        cond3 = model_part.CreateNewCondition("SurfaceCondition3D3N", 3, [5, 6, 8], model_part.GetProperties()[1])
        cond4 = model_part.CreateNewCondition("SurfaceCondition3D3N", 4, [5, 8, 7], model_part.GetProperties()[1])
        normal = cond3.GetGeometry().UnitNormal()
        cond3.SetValue(KratosMultiphysics.NORMAL, normal)
        cond4.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(5).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(6).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(7).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(8).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        solution = exact_integration.TestGetExactAreaIntegration(cond1, cond3)
        self.assertAlmostEqual(solution, 0.25)

        solution = exact_integration.TestGetExactAreaIntegration(cond1, cond4)
        self.assertAlmostEqual(solution, 0.25)

        solution = exact_integration.TestGetExactAreaIntegration(cond2, cond3)
        self.assertAlmostEqual(solution, 0.25)

        solution = exact_integration.TestGetExactAreaIntegration(cond2, cond4)
        self.assertAlmostEqual(solution, 0.25)

    def test_triangle_exact_integration_3(self):
        self._test_triangle_exact_integration_3(False)

    def test_triangle_exact_integration_3_delaunator(self):
        self._test_triangle_exact_integration_3(True)

    # QUADRILATERAL
    def _test_quadrilateral_exact_integration_1(self, use_delaunator = False):
        current_model = KratosMultiphysics.Model()

        model_part = current_model.CreateModelPart("Main")
        model_part.SetBufferSize(3)
        model_part.AddProperties(KratosMultiphysics.Properties(1))
        model_part.AddNodalSolutionStepVariable(KratosMultiphysics.NORMAL)

        normal = KratosMultiphysics.Vector(3)

        # Quadrilateral 1
        model_part.CreateNewNode(1, 0.00, 0.00, 0.00)
        model_part.CreateNewNode(2, 1.00, 0.00, 0.00)
        model_part.CreateNewNode(3, 1.00, 1.00, 0.00)
        model_part.CreateNewNode(4, 0.00, 1.00, 0.00)

        cond1 = model_part.CreateNewCondition("SurfaceCondition3D4N", 1, [1, 2, 3, 4], model_part.GetProperties()[1])
        normal = cond1.GetGeometry().UnitNormal()
        cond1.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(1).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(2).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(3).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(4).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        # Creating the utility:
        exact_integration = KratosMultiphysics.ExactMortarIntegrationUtility3D4N(2,1.0e6, 3, 1.0, use_delaunator)

        # Quadrilateral 2
        model_part.CreateNewNode(5, 0.00, 0.00, 0.01)
        model_part.CreateNewNode(6, 1.00, 0.00, 0.01)
        model_part.CreateNewNode(7, 1.00, 1.00, 0.01)
        model_part.CreateNewNode(8, 0.00, 1.00, 0.01)

        cond2 = model_part.CreateNewCondition("SurfaceCondition3D4N", 2, [5, 6, 7, 8], model_part.GetProperties()[1])
        normal = cond2.GetGeometry().UnitNormal()
        cond2.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(5).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(6).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(7).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(8).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        solution = exact_integration.TestGetExactAreaIntegration(cond1, cond2)
        self.assertAlmostEqual(solution, 1.0)

    def test_quadrilateral_exact_integration_1(self):
        self._test_quadrilateral_exact_integration_1(False)

    def test_quadrilateral_exact_integration_1_delaunator(self):
        self._test_quadrilateral_exact_integration_1(True)

    def _test_quadrilateral_exact_integration_2(self, use_delaunator = False):
        current_model = KratosMultiphysics.Model()

        model_part = current_model.CreateModelPart("Main")
        model_part.SetBufferSize(3)
        model_part.AddProperties(KratosMultiphysics.Properties(1))
        model_part.AddNodalSolutionStepVariable(KratosMultiphysics.NORMAL)

        normal = KratosMultiphysics.Vector(3)

        # Quadrilateral 1
        model_part.CreateNewNode(1, 0.00, 0.00, 0.00)
        model_part.CreateNewNode(2, 1.00, 0.00, 0.00)
        model_part.CreateNewNode(3, 1.00, 1.00, 0.00)
        model_part.CreateNewNode(4, 0.00, 1.00, 0.00)

        cond1 = model_part.CreateNewCondition("SurfaceCondition3D4N", 1, [1, 2, 3, 4], model_part.GetProperties()[1])
        normal = cond1.GetGeometry().UnitNormal()
        cond1.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(1).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(2).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(3).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(4).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        # Creating the utility:
        exact_integration = KratosMultiphysics.ExactMortarIntegrationUtility3D4N(2,1.0e6, 0, 1.0, use_delaunator)

        # Quadrilateral 2
        normal[2] = -1.0
        model_part.CreateNewNode(5, 0.50, 0.50, 0.01)
        model_part.CreateNewNode(6, 1.50, 0.50, 0.01)
        model_part.CreateNewNode(7, 1.50, 1.50, 0.01)
        model_part.CreateNewNode(8, 0.50, 1.50, 0.01)

        cond2 = model_part.CreateNewCondition("SurfaceCondition3D4N", 2, [5, 6, 7, 8], model_part.GetProperties()[1])
        normal = cond2.GetGeometry().UnitNormal()
        cond2.SetValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(5).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(6).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(7).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
        model_part.GetNode(8).SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)

        solution = exact_integration.TestGetExactAreaIntegration(cond1, cond2)
        self.assertAlmostEqual(solution, 0.25)

    def test_quadrilateral_exact_integration_2(self):
        self._test_quadrilateral_exact_integration_2(False)

    def test_quadrilateral_exact_integration_2_delaunator(self):
        self._test_quadrilateral_exact_integration_2(True)

    # Closed form overlap of one TRI3/TRI3 pair and one QUAD4/TRI3 pair
    _ANALYTICAL_CASES = (
        ([(12.5, 0.0, 0.0), (2.5, 10.0, 0.0), (12.5, 10.0, 0.0)], "SurfaceCondition3D3N",
         [(0.0, 0.0, 0.0), (10.0, 0.0, 0.0), (10.0, 10.0, 0.0)], "SurfaceCondition3D3N",
         "ExactMortarIntegrationUtility3D3N", 225.0 / 16.0),
        ([(0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (1.0, 2.0, 0.0), (0.0, 1.0, 0.0)], "SurfaceCondition3D4N",
         [(1.0, -0.2, 0.0), (0.1, 1.9, 0.0), (0.4, 1.3, 0.0)], "SurfaceCondition3D3N",
         "ExactMortarIntegrationUtility3D4N3N", 709.0 / 21000.0),
    )

    def _check_all_cyclic_orders(self, case_index):
        case = self._ANALYTICAL_CASES[case_index]
        slave_nodes, slave_name, master_nodes, master_name, utility_name, analytical_area = case
        for slave_shift in range(len(slave_nodes)):
            for master_shift in range(len(master_nodes)):
                model_part = KratosMultiphysics.Model().CreateModelPart("Main")
                model_part.SetBufferSize(3)
                model_part.AddProperties(KratosMultiphysics.Properties(1))
                model_part.AddNodalSolutionStepVariable(KratosMultiphysics.NORMAL)

                conditions = []
                faces = ((1, slave_nodes, slave_name, slave_shift), (10, master_nodes, master_name, master_shift))
                for first_id, nodes, condition_name, shift in faces:
                    rotated = [nodes[(i + shift) % len(nodes)] for i in range(len(nodes))]
                    for i, xyz in enumerate(rotated):
                        model_part.CreateNewNode(first_id + i, xyz[0], xyz[1], xyz[2])
                    node_ids = [first_id + i for i in range(len(rotated))]
                    condition = model_part.CreateNewCondition(
                        condition_name, first_id, node_ids, model_part.GetProperties()[1])
                    normal = condition.GetGeometry().UnitNormal()
                    condition.SetValue(KratosMultiphysics.NORMAL, normal)
                    for node in condition.GetGeometry():
                        node.SetSolutionStepValue(KratosMultiphysics.NORMAL, normal)
                    conditions.append(condition)

                exact_integration = getattr(KratosMultiphysics, utility_name)(2, 1.0e24, 0, 1.0, False)
                points = KratosMultiphysics.Matrix()
                self.assertTrue(exact_integration.TestGetExactIntegration(conditions[0], conditions[1], points))
                values = [points[i, j] for i in range(points.Size1()) for j in range(points.Size2())]
                self.assertTrue(all(math.isfinite(value) for value in values))
                weights = math.fsum(points[i, 2] for i in range(points.Size1()))
                self.assertAlmostEqual(weights / analytical_area, 1.0, delta=1.0e-12)
                area = exact_integration.TestGetExactAreaIntegration(conditions[0], conditions[1])
                self.assertAlmostEqual(area / analytical_area, 1.0, delta=1.0e-12)

    def test_triangle_triangle_analytical_overlap(self):
        self._check_all_cyclic_orders(0)

    def test_quadrilateral_triangle_analytical_overlap(self):
        self._check_all_cyclic_orders(1)

if __name__ == '__main__':
    KratosUnittest.main()
