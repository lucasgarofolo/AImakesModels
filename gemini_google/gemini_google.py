# import adsk.core, adsk.fusion, traceback

# def run(context):
#     ui = None
#     try:
#         app = adsk.core.Application.get()
#         ui  = app.userInterface
#         design = adsk.fusion.Design.cast(app.activeProduct)
        
#         # 1. Criar um novo componente chamado 'Cubo_Calibracao'
#         rootComp = design.rootComponent
#         allOccs = rootComp.occurrences
#         newOcc = allOccs.addNewComponent(adsk.core.Matrix3D.create())
#         newComp = newOcc.component
#         newComp.name = "Cubo_Calibracao"
        
#         # 2. Criar um Sketch no plano XY
#         sketches = newComp.sketches
#         xyPlane = newComp.xYConstructionPlane
#         sketch = sketches.add(xyPlane)
        
#         # 3. Desenhar um Retângulo de Centro (50mm x 50mm)
#         # Nota: A API trabalha internamente em centímetros (5.0 cm = 50 mm)
#         lines = sketch.sketchCurves.sketchLines
#         centerPoint = adsk.core.Point3D.create(0, 0, 0)
#         cornerPoint = adsk.core.Point3D.create(2.5, 2.5, 0)
#         lines.addCenterPointRectangle(centerPoint, cornerPoint)
        
#         # 4. Selecionar o perfil (profile) criado
#         prof = sketch.profiles.item(0)
        
#         # 5. Criar a Extrusão (50 mm de altura)
#         extrudes = newComp.features.extrudeFeatures
#         distance = adsk.core.ValueInput.createByReal(5.0) # 5 cm
        
#         extInput = extrudes.createInput(prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
#         extInput.setDistanceExtent(False, distance)
        
#         extrudes.add(extInput)
        
#         ui.messageBox('Cubo de Calibração criado com sucesso!')

#     except:
#         if ui:
#             ui.messageBox('Falha:\n{}'.format(traceback.format_exc()))

# import adsk.core, adsk.fusion, traceback
# import math

# def run(context):
#     ui = None
#     try:
#         app = adsk.core.Application.get()
#         ui  = app.userInterface
#         design = adsk.fusion.Design.cast(app.activeProduct)
        
#         # 1. Correção: Definir unidades para Milímetros
#         unitsMgr = design.fusionUnitsManager
#         unitsMgr.distanceDisplayUnits = adsk.fusion.DistanceUnits.MillimeterDistanceUnits
        
#         rootComp = design.rootComponent
        
#         # 2. Criar Sketch no plano XZ
#         sketches = rootComp.sketches
#         xzPlane = rootComp.xZConstructionPlane
#         sketch = sketches.add(xzPlane)
        
#         # 3. Geometria do Triângulo Equilátero (Lado = 40mm = 4cm)
#         L = 4.0 
#         R = L / math.sqrt(3)      # Raio da circunferência circunscrita
#         apotema = R / 2           # Distância do centro à base
        
#         # Coordenadas dos 3 vértices (X, Y no plano do sketch)
#         # O plano XZ do Fusion trata o "Y" do sketch como o "Z" do mundo real
#         p1 = adsk.core.Point3D.create(0, R, 0)                  # Topo
#         p2 = adsk.core.Point3D.create(L/2, -apotema, 0)         # Base direita
#         p3 = adsk.core.Point3D.create(-L/2, -apotema, 0)        # Base esquerda
        
#         # 4. Desenhar as linhas
#         lines = sketch.sketchCurves.sketchLines
#         lines.addByTwoPoints(p1, p2)
#         lines.addByTwoPoints(p2, p3)
#         lines.addByTwoPoints(p3, p1)
        
#         # 5. Extrusão de 60mm (6cm)
#         prof = sketch.profiles.item(0)
#         extrudes = rootComp.features.extrudeFeatures
#         dist = adsk.core.ValueInput.createByReal(6.0)
        
#         extInput = extrudes.createInput(prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
#         extInput.setDistanceExtent(False, dist)
        
#         extrudes.add(extInput)

#     except:
#         if ui:
#             ui.messageBox('Falha:\n{}'.format(traceback.format_exc()))

# import adsk.core, adsk.fusion, traceback

# def run(context):
#     ui = None
#     try:
#         app = adsk.core.Application.get()
#         ui  = app.userInterface
#         design = adsk.fusion.Design.cast(app.activeProduct)
#         rootComp = design.rootComponent
        
#         # 1. Criar Sketch no plano XY
#         sketches = rootComp.sketches
#         xyPlane = rootComp.xYConstructionPlane
#         sketch = sketches.add(xyPlane)
        
#         # 2. Desenhar Círculo (Diâmetro 30mm = 3.0cm)
#         circles = sketch.sketchCurves.sketchCircles
#         centerPoint = adsk.core.Point3D.create(0, 0, 0)
#         circles.addByCenterRadius(centerPoint, 1.5) # Raio de 1.5cm para diâmetro de 30mm
        
#         # 3. Extrusão (100mm = 10.0cm)
#         prof = sketch.profiles.item(0)
#         extrudes = rootComp.features.extrudeFeatures
#         dist = adsk.core.ValueInput.createByReal(10.0)
        
#         extInput = extrudes.createInput(prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
#         extInput.setDistanceExtent(False, dist)
#         extFeature = extrudes.add(extInput)
        
#         # 4. Identificar as Arestas para o Fillet
#         # Pegamos o corpo (BRepBody) que acabou de ser criado pela extrusão
#         targetBody = extFeature.bodies.item(0)
#         edgesToFillet = adsk.core.ObjectCollection.create()
        
#         # Filtramos apenas as arestas que pertencem a curvas circulares
#         for edge in targetBody.edges:
#             if edge.geometry.surfaceType == adsk.core.SurfaceTypes.CylinderSurfaceType or \
#                edge.geometry.curveType == adsk.core.Curve3DTypes.Circle3DCurveType:
#                 edgesToFillet.add(edge)
        
#         # 5. Aplicar o Fillet (2mm = 0.2cm)
#         fillets = rootComp.features.filletFeatures
#         filletInput = fillets.createInput()
        
#         radius = adsk.core.ValueInput.createByReal(0.2)
#         filletInput.addConstantRadiusEdgeSet(edgesToFillet, radius, True)
        
#         fillets.add(filletInput)

#     except:
#         if ui:
#             ui.messageBox('Falha:\n{}'.format(traceback.format_exc()))

# import adsk.core, adsk.fusion, traceback

# def run(context):
#     ui = None
#     try:
#         app = adsk.core.Application.get()
#         ui  = app.userInterface
#         design = adsk.fusion.Design.cast(app.activeProduct)
        
#         if not design:
#             ui.messageBox('Não há um design ativo.')
#             return

#         rootComp = design.rootComponent
#         allOccs = rootComp.occurrences

#         # --- COMPONENTE 1: ARO ---
#         aroOcc = allOccs.addNewComponent(adsk.core.Matrix3D.create())
#         aroComp = aroOcc.component
#         aroComp.name = "Aro"

#         # Planos Locais
#         planeAro = aroComp.xYConstructionPlane
#         sketchesAro = aroComp.sketches
#         extrudesAro = aroComp.features.extrudeFeatures
        
#         # 1. Base do Aro (Disco de 104mm x 3mm)
#         # Note: A base é sólida para formar o "fundo" da prensa
#         baseSketch = sketchesAro.add(planeAro)
#         baseSketch.sketchCurves.sketchCircles.addByCenterRadius(adsk.core.Point3D.create(0,0,0), 5.2) # Raio 52mm
        
#         baseProf = baseSketch.profiles.item(0)
#         baseInput = extrudesAro.createInput(baseProf, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
#         baseInput.setDistanceExtent(False, adsk.core.ValueInput.createByReal(0.3)) # 3mm
#         extrudesAro.add(baseInput)

#         # 2. Parede Lateral (Anel sobre a base)
#         # Diâmetro Externo: 104mm (Raio 5.2) | Diâmetro Interno: 100mm (Raio 5.0)
#         wallSketch = sketchesAro.add(planeAro)
#         wallSketch.sketchCurves.sketchCircles.addByCenterRadius(adsk.core.Point3D.create(0,0,0), 5.2)
#         wallSketch.sketchCurves.sketchCircles.addByCenterRadius(adsk.core.Point3D.create(0,0,0), 5.0)
        
#         # Seleciona o perfil do ANEL (a área entre os dois círculos)
#         # Iteramos para encontrar o perfil com a área correta (o anel)
#         outerProf = None
#         for prof in wallSketch.profiles:
#             if prof.profileLoops.count == 2: # Um perfil com 2 loops é o anel
#                 outerProf = prof
#                 break
        
#         if not outerProf: outerProf = wallSketch.profiles.item(0)

#         # Extrusão da Parede (22mm para cima a partir do topo da base)
#         wallInput = extrudesAro.createInput(outerProf, adsk.fusion.FeatureOperations.JoinFeatureOperation)
#         startFromTop = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(0.3))
#         wallInput.startExtent = startFromTop
#         wallInput.setDistanceExtent(False, adsk.core.ValueInput.createByReal(2.2)) # 22mm
#         extrudesAro.add(wallInput)

#         # --- COMPONENTE 2: TAMPA ---
#         # Posicionamento lateral para não sobrepor (120mm de offset)
#         trans = adsk.core.Matrix3D.create()
#         trans.translation = adsk.core.Vector3D.create(12.0, 0, 0)
#         tampaOcc = allOccs.addNewComponent(trans)
#         tampaComp = tampaOcc.component
#         tampaComp.name = "Tampa"
        
#         planeTampa = tampaComp.xYConstructionPlane
#         sketchesTampa = tampaComp.sketches
#         extrudesTampa = tampaComp.features.extrudeFeatures
        
#         # 1. Disco da Tampa (99.5mm diam / 4mm altura)
#         tampaBaseSketch = sketchesTampa.add(planeTampa)
#         tampaBaseSketch.sketchCurves.sketchCircles.addByCenterRadius(adsk.core.Point3D.create(0,0,0), 4.975) # Raio 49.75mm
        
#         tampaProf = tampaBaseSketch.profiles.item(0)
#         tampaInput = extrudesTampa.createInput(tampaProf, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
#         tampaInput.setDistanceExtent(False, adsk.core.ValueInput.createByReal(0.4)) # 4mm
#         extrudesTampa.add(tampaInput)

#         # 2. Pegador Central (20mm diam / 20mm altura)
#         pegadorSketch = sketchesTampa.add(planeTampa)
#         pegadorSketch.sketchCurves.sketchCircles.addByCenterRadius(adsk.core.Point3D.create(0,0,0), 1.0) # Raio 10mm
        
#         pegadorProf = pegadorSketch.profiles.item(0)
#         pegadorInput = extrudesTampa.createInput(pegadorProf, adsk.fusion.FeatureOperations.JoinFeatureOperation)
#         startPegador = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(0.4))
#         pegadorInput.startExtent = startPegador
#         pegadorInput.setDistanceExtent(False, adsk.core.ValueInput.createByReal(2.0)) # 20mm
#         extrudesTampa.add(pegadorInput)

#         ui.messageBox('Prensa de Hambúrguer e Tampa geradas com sucesso!\nO Aro possui interior de 100mm e a tampa 99.5mm.')

#     except:
#         if ui:
#             ui.messageBox('Falha:\n{}'.format(traceback.format_exc()))

import adsk.core, adsk.fusion, traceback

def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui  = app.userInterface
        design = adsk.fusion.Design.cast(app.activeProduct)
        
        rootComp = design.rootComponent
        allOccs = rootComp.occurrences

        # --- COMPONENTE 1: ARO (CILINDRO VAZADO) ---
        aroOcc = allOccs.addNewComponent(adsk.core.Matrix3D.create())
        aroComp = aroOcc.component
        aroComp.name = "Aro_Vazado"

        sketchesAro = aroComp.sketches
        planeAro = aroComp.xYConstructionPlane
        aroSketch = sketchesAro.add(planeAro)
        
        # Desenha os dois círculos para criar o perfil do anel
        # Diâmetro 104mm (Raio 5.2cm) e 100mm (Raio 5.0cm)
        aroSketch.sketchCurves.sketchCircles.addByCenterRadius(adsk.core.Point3D.create(0,0,0), 5.2)
        aroSketch.sketchCurves.sketchCircles.addByCenterRadius(adsk.core.Point3D.create(0,0,0), 5.0)
        
        # Lógica robusta para encontrar o perfil do ANEL
        # O perfil do anel é aquele que possui dois loops (o externo e o interno)
        anelProf = None
        for p in aroSketch.profiles:
            if p.profileLoops.count == 2:
                anelProf = p
                break
        
        # Se falhar na detecção por loops, pegamos o último (comportamento padrão)
        if not anelProf:
            anelProf = aroSketch.profiles.item(aroSketch.profiles.count - 1)
        
        extrudesAro = aroComp.features.extrudeFeatures
        aroInput = extrudesAro.createInput(anelProf, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        aroInput.setDistanceExtent(False, adsk.core.ValueInput.createByReal(2.5)) # 25mm de altura
        extrudesAro.add(aroInput)

        # --- COMPONENTE 2: FUNDO REMOVÍVEL (99.5mm) ---
        fundoOcc = allOccs.addNewComponent(adsk.core.Matrix3D.create())
        fundoComp = fundoOcc.component
        fundoComp.name = "Fundo_Movel"
        
        fundoSketch = fundoComp.sketches.add(fundoComp.xYConstructionPlane)
        fundoSketch.sketchCurves.sketchCircles.addByCenterRadius(adsk.core.Point3D.create(0,0,0), 4.975)
        
        fundoProf = fundoSketch.profiles.item(0)
        extrudesFundo = fundoComp.features.extrudeFeatures
        fundoInput = extrudesFundo.createInput(fundoProf, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        fundoInput.setDistanceExtent(False, adsk.core.ValueInput.createByReal(0.3)) # 3mm espessura
        extrudesFundo.add(fundoInput)

        # --- COMPONENTE 3: TAMPA PRENSADORA (99.5mm) ---
        transTampa = adsk.core.Matrix3D.create()
        transTampa.translation = adsk.core.Vector3D.create(12.0, 0, 0) # Afasta 12cm para o lado
        tampaOcc = allOccs.addNewComponent(transTampa)
        tampaComp = tampaOcc.component
        tampaComp.name = "Tampa_Prensadora"
        
        tampaSketch = tampaComp.sketches.add(tampaComp.xYConstructionPlane)
        tampaSketch.sketchCurves.sketchCircles.addByCenterRadius(adsk.core.Point3D.create(0,0,0), 4.975)
        
        tampaProf = tampaSketch.profiles.item(0)
        extrudesTampa = tampaComp.features.extrudeFeatures
        tampaInput = extrudesTampa.createInput(tampaProf, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        tampaInput.setDistanceExtent(False, adsk.core.ValueInput.createByReal(0.4)) # 4mm espessura
        extrudesTampa.add(tampaInput)

        # Pegador da Tampa
        pegadorSketch = tampaComp.sketches.add(tampaComp.xYConstructionPlane)
        pegadorSketch.sketchCurves.sketchCircles.addByCenterRadius(adsk.core.Point3D.create(0,0,0), 1.0)
        
        pegadorProf = pegadorSketch.profiles.item(0)
        pegadorInput = extrudesTampa.createInput(pegadorProf, adsk.fusion.FeatureOperations.JoinFeatureOperation)
        # Começa no topo da tampa (0.4cm)
        pegadorInput.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(0.4))
        pegadorInput.setDistanceExtent(False, adsk.core.ValueInput.createByReal(2.0)) # 20mm de pegador
        extrudesTampa.add(pegadorInput)

        ui.messageBox('Prensa Finalizada!\nO Aro agora é um tubo vazado.')

    except:
        if ui:
            ui.messageBox('Falha:\n{}'.format(traceback.format_exc()))