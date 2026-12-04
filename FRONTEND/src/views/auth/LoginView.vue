<template>
  <div class="login-shell">
    <section class="login-panel login-panel--form">
      <div class="login-form-head">
        <p class="login-form-brand">VS-Contratos</p>
      </div>

      <form class="login-form" @submit.prevent="handleSubmit">
        <label class="field-group">
          <span>Login</span>
          <input v-model="credentials.username" class="field" placeholder="ana.souza" required type="text" />
        </label>

        <label class="field-group">
          <span>Senha</span>
          <div class="password-field">
            <input v-model="credentials.password" class="field" placeholder="123456" required :type="showPassword ? 'text' : 'password'" @keydown="checkCapsLock" @keyup="checkCapsLock" @blur="capsLockOn = false" />
            <button type="button" class="password-field__toggle" :aria-label="showPassword ? 'Ocultar senha' : 'Mostrar senha'" :title="showPassword ? 'Ocultar senha' : 'Mostrar senha'" @click="showPassword = !showPassword">{{ showPassword ? '◉' : '○' }}</button>
          </div>
          <small v-if="capsLockOn" class="caps-lock-warning">Caps Lock está ligado</small>
        </label>

        <button class="primary-button primary-button--block" :disabled="auth.state.loading" type="submit">
          {{ auth.state.loading ? 'Autenticando...' : 'Entrar no sistema' }}
        </button>
      </form>

      <p v-if="auth.state.error" class="feedback feedback--error">{{ auth.state.error }}</p>
    </section>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'

import { useAuthController } from '@/controllers/useAuthController'

const auth = useAuthController()
const router = useRouter()
const showPassword = ref(false)
const capsLockOn = ref(false)

const credentials = reactive({
  username: 'ana.souza',
  password: '123456',
})

async function handleSubmit() {
  try {
    await auth.login({ ...credentials })
    await router.push({ name: 'dashboard' })
  } catch {
    return
  }
}

function checkCapsLock(event: KeyboardEvent) {
  capsLockOn.value = event.getModifierState('CapsLock')
}
</script>

<style scoped>
.password-field{position:relative}.password-field .field{padding-right:42px}.password-field__toggle{position:absolute;top:50%;right:7px;transform:translateY(-50%);border:0;background:transparent;color:#52697a;font-size:19px;line-height:1;cursor:pointer}.password-field__toggle:hover{color:var(--accent-strong)}.caps-lock-warning{display:block;margin-top:5px;color:#b13a2e;font-size:11px;font-weight:700}
.password-field__toggle{display:grid;place-items:center;width:28px;height:28px;font-size:0}.password-field__toggle::before{width:19px;height:19px;content:'';background:center/contain no-repeat url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%2352697a' stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M2.5 12s3.5-6 9.5-6 9.5 6 9.5 6-3.5 6-9.5 6-9.5-6-9.5-6Z'/%3E%3Ccircle cx='12' cy='12' r='2.6'/%3E%3C/svg%3E")}
</style>
