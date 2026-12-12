# 有限时间只能跨过有限个平方尺度份额格

ising-max-03，Lacia。接[平方尺度 (3)](squarewidth.md)（`74916e06`）、[内调和 (2)](twin.md)（`04d1194e`）与[联合密度 (1)–(3)](kernel.md)及其候选输入。两中心距 $\gtrsim R_i$。置 $\epsilon_i=R_i^{-2}$，$D_i$ 为距两中心的距离，$V_i=H_{D_i^2}$，$U_i=V_i/b$，$\tau_i=p_i(d_i)$，$d_i$ 为联合密度稿的光滑份额剖面。全页先限原列 $0<b_- \le b\le b_+<\infty$。

## 速度

写 $C_i(t)=\cos(t\sqrt{2a_i})$。对固定 $L,T>0$，任意实 $\lambda$ 和 $|t|\le T$，有
$$
 \boxed{\quad
   \mathbf1_{\sqrt U_i\le L}\mathbf1_{\tau_i\ge\lambda+C_{L,T}\epsilon_i}
         C_i(t)\mathbf1_{\tau_i\le\lambda}\mathbf1_{\sqrt U_i\le L}
                =0 .
       \quad}                                                       \tag{1}
$$
下标 $\sqrt U_i$ 表 $\sqrt{U_i}$。同式也可取 $\cos(t\sqrt{2ba_i})$。可将间隙换成 $C_{b_\pm}\epsilon_i |t|(L+|t|)$，$t\ne0$。

按质量型，
$$
     \sqrt{\Gamma_{2a_i}(\sqrt{U_i})}\le C,\qquad
     \sqrt{\Gamma_{2a_i}(\tau_i)}
                              \le C\epsilon_i\sqrt{U_i}.
$$
用 $\alpha=(\tau_i-\lambda)_+\wedge d$，取 $\gamma(\sqrt{U_i})$ 在 $L$ 以内为一，在 $L+K|t|$ 以外为零，值在 $[0,1]$，导数至多 $2/(K|t|)$。对 $F=\alpha\gamma$，
$$
         \sqrt{\Gamma_{2a_i}(F)}
                  \le C\epsilon_i(L+K|t|)+2Cd/(K|t|) .
$$
先固定足够大的 $K$，再取 $d=C'\epsilon_i|t|(L+|t|)$，右边严格小于 $d/|t|$。可先对折点取有相同 Lipschitz 上盖的光滑逼近，谱间隙只损失任意小量。两槽的 $F$ 谱分别为 $d$ 和零，按内调和稿 (2) 的共轭热核和余弦反演得 (1)。同样证明只用 $\sqrt U_i$ 给 $C_i(t)$ 的速度至多 $b_-^{-1/2}$。

## 未给共同上确界的乘子

令 $v_i$ 为有界向量，假设在份额内段 $J\Subset(0,1)$ 的每个长 $\epsilon_i$ 区间 $I'$ 上
$$
                         \|\mathbf1_{\tau_i\in I'}v_i\|^2
                                           \le C\epsilon_i .        \tag{2}
$$
$G_i=f_i(\tau_i)$，$f_i$ 光滑支在 $J$ 内的固定紧段。对固定 $L,T$ 及 $|t|\le T$，有
$$
 \boxed{\quad
      \|\mathbf1_{\sqrt U_i\le L}
          [C_i(t),G_i]\mathbf1_{\sqrt U_i\le L}v_i\|
                  \le C_{L,T}\epsilon_i\|f_i'\|_2 .
       \quad}                                                       \tag{3}
$$
允许更改任一槽的长度窗，只需都在 $[0,L]$。确实按 $\epsilon_i$ 分格后，压缩余弦的矩阵只有共同有限条对角线。对 $l$ 格到 $j$ 格的每一项，减去 $f_i$ 在 $l$ 格中点的常数，两槽中的乘子大小都至多 $C\sqrt{\epsilon_i}\|f_i'\|_{L^2(I_l^*)}$，其中 $I_l^*$ 为该格扩到包含相关各格。输入格范数由 (2) 至多 $C\sqrt{\epsilon_i}$。沿每条对角线用输出正交，每个 $I_l^*$ 的重叠数有界，得 (3)。此处没有使 $\|f_i'\|_\infty$ 与 $\epsilon_i^{-1}$ 比较。

若 $\epsilon_i\|f_i'\|_2\to0$ 且 $G_i C_i(t)v_i$ 对 $|t|\le T$ 在 $U_i$ 上一致谱紧（含 $t=0$），则
$$
       \sup_{|t|\le T}\|[C_i(t),G_i] v_i\|\to_\omega0 .              \tag{4}
$$
说明去两端窗的一点。先只按**输出**的互不相交单位长度格 $n\le\sqrt U_i<n+1$ 分段。每段输入只需 $\sqrt U_i\le n+1+b_-^{-1/2}T$，由 (1) 前的长度传播。因而固定输出窗内的误差趋零。两项的输出尾分别由传播和所设的谱紧性消去，得 (4)。
