import { Routes } from '@angular/router';
import { GeneratorComponent } from './features/generator/generator.component';
import { CollectionsComponent } from './features/collections/collections.component';

export const routes: Routes = [
  { path: '', redirectTo: 'generate', pathMatch: 'full' },
  { path: 'generate', component: GeneratorComponent },
  { path: 'collections', component: CollectionsComponent },
  { path: '**', redirectTo: 'generate' },
];
