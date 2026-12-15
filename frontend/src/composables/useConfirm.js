import { reactive } from "vue";

const confirmState = reactive({
  visible: false,
  targetRect: null,
  title: "Confirm Action",
  message: "",
  confirmText: "Confirm",
  cancelText: "Cancel",
  variant: "danger",
  resolveFn: null,
});

export function useConfirm() {
  function confirmAction({
    target = null,
    title = "Confirm Action",
    message = "Are you sure you want to proceed?",
    confirmText = "Confirm",
    cancelText = "Cancel",
    variant = "danger",
  } = {}) {
    confirmState.title = title;
    confirmState.message = message;
    confirmState.confirmText = confirmText;
    confirmState.cancelText = cancelText;
    confirmState.variant = variant;
    confirmState.targetRect = target?.getBoundingClientRect ? target.getBoundingClientRect() : null;
    confirmState.visible = true;

    return new Promise((resolve) => {
      confirmState.resolveFn = resolve;
    });
  }

  function handleConfirm() {
    confirmState.visible = false;
    confirmState.targetRect = null;
    if (confirmState.resolveFn) {
      confirmState.resolveFn(true);
      confirmState.resolveFn = null;
    }
  }

  function handleCancel() {
    confirmState.visible = false;
    confirmState.targetRect = null;
    if (confirmState.resolveFn) {
      confirmState.resolveFn(false);
      confirmState.resolveFn = null;
    }
  }

  return {
    confirmState,
    confirmAction,
    handleConfirm,
    handleCancel,
  };
}
