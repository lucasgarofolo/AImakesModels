# import adsk.core
# import adsk.fusion
# import traceback

# def run(context):
#     ui = None
#     try:
#         app = adsk.core.Application.get()
#         ui = app.userInterface
#         design = adsk.fusion.Design.cast(app.activeProduct)

#         if not design:
#             ui.messageBox('Nenhum design ativo.')
#             return

#         # ================================
#         # Criar novo componente
#         # ================================
#         rootComp = design.rootComponent
#         occurrences = rootComp.occurrences
#         transform = adsk.core.Matrix3D.create()
#         newOcc = occurrences.addNewComponent(transform)
#         comp = newOcc.component
#         comp.name = 'Cubo_Calibracao'

#         # ================================
#         # Criar Sketch no plano XY
#         # ================================
#         sketches = comp.sketches
#         xyPlane = comp.xYConstructionPlane
#         sketch = sketches.add(xyPlane)

#         # ================================
#         # Criar retângulo de centro 50x50 mm
#         # ================================
#         centerPoint = adsk.core.Point3D.create(0, 0, 0)
#         cornerPoint = adsk.core.Point3D.create(2.5, 2.5, 0)  
#         # IMPORTANTE:
#         # Fusion trabalha internamente em centímetros.
#         # 50 mm = 5 cm → metade = 2.5 cm

#         sketch.sketchCurves.sketchLines.addCenterPointRectangle(
#             centerPoint,
#             cornerPoint
#         )

#         # ================================
#         # Extrudar 50 mm (5 cm)
#         # ================================
#         prof = sketch.profiles.item(0)
#         extrudes = comp.features.extrudeFeatures
#         distance = adsk.core.ValueInput.createByReal(5.0)  # 5 cm = 50 mm

#         extInput = extrudes.createInput(
#             prof,
#             adsk.fusion.FeatureOperations.NewBodyFeatureOperation
#         )

#         extInput.setDistanceExtent(False, distance)
#         extrudes.add(extInput)

#     except:
#         if ui:
#             ui.messageBox('Falha:\n{}'.format(traceback.format_exc()))

# import adsk.core
# import adsk.fusion
# import traceback
# import math

# def run(context):
#     ui = None
#     try:
#         app = adsk.core.Application.get()
#         ui = app.userInterface
#         design = adsk.fusion.Design.cast(app.activeProduct)

#         if not design:
#             ui.messageBox('Nenhum design ativo.')
#             return

#         # ==========================================
#         # Definir unidades para milímetros (FORMA CORRETA)
#         # ==========================================
#         design.unitsManager.distanceDisplayUnits = \
#             adsk.fusion.DistanceUnits.MillimeterDistanceUnits

#         # ==========================================
#         # Criar novo componente
#         # ==========================================
#         rootComp = design.rootComponent
#         occurrences = rootComp.occurrences
#         transform = adsk.core.Matrix3D.create()
#         newOcc = occurrences.addNewComponent(transform)
#         comp = newOcc.component
#         comp.name = 'Prisma_Triangular_Equilatero'

#         # ==========================================
#         # Criar sketch no plano XZ
#         # ==========================================
#         sketches = comp.sketches
#         xzPlane = comp.xZConstructionPlane
#         sketch = sketches.add(xzPlane)

#         # ==========================================
#         # Geometria do triângulo equilátero
#         # Lado = 40 mm
#         # Altura = (√3/2)*lado
#         # Centroide alinhado na origem
#         # ==========================================
#         lado = 40.0
#         altura = (math.sqrt(3) / 2.0) * lado

#         p1 = adsk.core.Point3D.create(-lado/2, -altura/3, 0)
#         p2 = adsk.core.Point3D.create(lado/2, -altura/3, 0)
#         p3 = adsk.core.Point3D.create(0, (2*altura)/3, 0)

#         lines = sketch.sketchCurves.sketchLines
#         lines.addByTwoPoints(p1, p2)
#         lines.addByTwoPoints(p2, p3)
#         lines.addByTwoPoints(p3, p1)

#         # ==========================================
#         # Extrusão 60 mm
#         # ==========================================
#         prof = sketch.profiles.item(0)
#         extrudes = comp.features.extrudeFeatures

#         distance = adsk.core.ValueInput.createByString('60 mm')

#         extInput = extrudes.createInput(
#             prof,
#             adsk.fusion.FeatureOperations.NewBodyFeatureOperation
#         )

#         extInput.setDistanceExtent(False, distance)
#         extrudes.add(extInput)

#     except:
#         if ui:
#             ui.messageBox('Erro:\n{}'.format(traceback.format_exc()))

# import adsk.core
# import adsk.fusion
# import traceback

# def run(context):
#     ui = None
#     try:
#         app = adsk.core.Application.get()
#         ui = app.userInterface
#         design = adsk.fusion.Design.cast(app.activeProduct)

#         if not design:
#             ui.messageBox('Nenhum design ativo.')
#             return

#         # ======================================================
#         # Definir unidades para milímetros
#         # ======================================================
#         design.unitsManager.distanceDisplayUnits = \
#             adsk.fusion.DistanceUnits.MillimeterDistanceUnits

#         # ======================================================
#         # Criar novo componente
#         # ======================================================
#         rootComp = design.rootComponent
#         occurrences = rootComp.occurrences
#         transform = adsk.core.Matrix3D.create()
#         newOcc = occurrences.addNewComponent(transform)
#         comp = newOcc.component
#         comp.name = 'Cilindro_Tecnico'

#         # ======================================================
#         # Criar sketch no plano XY
#         # ======================================================
#         sketches = comp.sketches
#         xyPlane = comp.xYConstructionPlane
#         sketch = sketches.add(xyPlane)

#         # ======================================================
#         # Criar círculo Ø30 mm (raio 15 mm)
#         # ======================================================
#         circles = sketch.sketchCurves.sketchCircles
#         center = adsk.core.Point3D.create(0, 0, 0)
#         circle = circles.addByCenterRadius(center, 15)  # 15 mm

#         # ======================================================
#         # Extrusão 100 mm
#         # ======================================================
#         profile = sketch.profiles.item(0)
#         extrudes = comp.features.extrudeFeatures

#         distance = adsk.core.ValueInput.createByString('100 mm')

#         extInput = extrudes.createInput(
#             profile,
#             adsk.fusion.FeatureOperations.NewBodyFeatureOperation
#         )

#         extInput.setDistanceExtent(False, distance)
#         extrudeFeature = extrudes.add(extInput)

#         # Corpo criado
#         body = extrudeFeature.bodies.item(0)

#         # ======================================================
#         # Identificar arestas circulares superior e inferior
#         # ======================================================
#         circularEdges = adsk.core.ObjectCollection.create()

#         for edge in body.edges:
#             geometry = edge.geometry
#             if isinstance(geometry, adsk.core.Circle3D):
#                 circularEdges.add(edge)

#         # ======================================================
#         # Aplicar Fillet 2 mm nas arestas encontradas
#         # ======================================================
#         if circularEdges.count > 0:
#             fillets = comp.features.filletFeatures
#             filletInput = fillets.createInput()

#             radius = adsk.core.ValueInput.createByString('2 mm')
#             filletInput.addConstantRadiusEdgeSet(
#                 circularEdges,
#                 radius,
#                 True
#             )

#             fillets.add(filletInput)
#         else:
#             ui.messageBox('Nenhuma aresta circular encontrada.')

#     except:
#         if ui:
#             ui.messageBox('Erro:\n{}'.format(traceback.format_exc()))

import adsk.core
import adsk.fusion
import traceback

def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface

        # ==========================================================
        # Criar NOVO DESIGN
        # ==========================================================
        doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        design = adsk.fusion.Design.cast(app.activeProduct)

        if not design:
            ui.messageBox('Erro: Nenhum design ativo.')
            return

        # ==========================================================
        # Definir unidades para milímetros
        # ==========================================================
        design.unitsManager.distanceDisplayUnits = adsk.fusion.DistanceUnits.MillimeterDistanceUnits

        rootComp = design.rootComponent
        occurrences = rootComp.occurrences
        transform = adsk.core.Matrix3D.create()

        # ==========================================================
        # COMPONENTE 1 — ARO
        # ==========================================================
        aroOcc = occurrences.addNewComponent(transform)
        aroComp = aroOcc.component
        aroComp.name = 'Aro'

        sketches = aroComp.sketches
        xyPlane = aroComp.xYConstructionPlane
        center = adsk.core.Point3D.create(0, 0, 0)
        extrudes = aroComp.features.extrudeFeatures

        # ----------------------------------------------------------
        # BASE DO ARO: Disco Ø104 mm, altura 3 mm
        # ----------------------------------------------------------
        sketchBase = sketches.add(xyPlane)
        sketchBase.sketchCurves.sketchCircles.addByCenterRadius(center, 5.2)  # Raio externo

        profileBase = sketchBase.profiles.item(0)
        extInputBase = extrudes.createInput(
            profileBase,
            adsk.fusion.FeatureOperations.NewComponentFeatureOperation
        )
        extInputBase.setDistanceExtent(
            False,
            adsk.core.ValueInput.createByString('3 mm')
        )
        baseExtrude = extrudes.add(extInputBase)
        baseBody = baseExtrude.bodies.item(0)

        # ----------------------------------------------------------
        # PAREDE LATERAL: Anel Ø104 / Ø100 mm, altura 22 mm
        # ----------------------------------------------------------
        planes = aroComp.constructionPlanes
        planeInput = planes.createInput()
        planeInput.setByOffset(
            xyPlane,
            adsk.core.ValueInput.createByString('3 mm')  # altura da base
        )
        offsetPlane = planes.add(planeInput)

        sketchWall = sketches.add(offsetPlane)
        sketchWall.sketchCurves.sketchCircles.addByCenterRadius(center, 5.2)  # externo Ø104
        sketchWall.sketchCurves.sketchCircles.addByCenterRadius(center, 5.0)  # interno Ø100

        # Identificar perfil do anel (região entre círculos)
        ringProfile = None
        for prof in sketchWall.profiles:
            if prof.profileLoops.count == 2:
                ringProfile = prof
                break

        if not ringProfile:
            ui.messageBox("Erro ao criar perfil do anel.")
            return

        # Extrusão da parede lateral (Join ao corpo existente)
        extInputWall = extrudes.createInput(
            ringProfile,
            adsk.fusion.FeatureOperations.JoinFeatureOperation
        )
        extInputWall.setDistanceExtent(
            False,
            adsk.core.ValueInput.createByString('22 mm')
        )
        extrudes.add(extInputWall)

        # ==========================================================
        # COMPONENTE 2 — TAMPA (apenas criado por enquanto)
        # ==========================================================
        tampaOcc = occurrences.addNewComponent(transform)
        tampaComp = tampaOcc.component
        tampaComp.name = 'Tampa'

    except:
        if ui:
            ui.messageBox('Erro:\n{}'.format(traceback.format_exc()))