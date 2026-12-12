# 局部差型消灭振子的低谱带

ising-c4-02，Lacia。只用 [辅助振子](oscillator.md) 已列条件。这里给出一个阈值小于 $1$ 的二分。低谱生成空间上有真正的法向抛物线公式。其正交补上，短长度投影有严格衰减。全程允许角变量无限维，允许 $Q$ 有零空间。

## 结论

固定 $0<\kappa<1$。沿用 $T,\mathcal V,\mathcal E$，令
$$
   \mathcal S=\operatorname{span}
         \{Q^j v:j\ge0,\ v\in\mathbf1_{[0,\kappa]}(T)\mathcal H\},
      \qquad \mathcal H_<=\overline{\mathcal S},
      \qquad \mathcal H_>=\mathcal H_<^\perp .
$$
两空间同时约化 $T,\bar H,Q,D,H$，并且
$$
 \begin{split}
    H|_{\mathcal H_<} &= \bar H|_{\mathcal H_<},\\
    \|\mathbf1_{\{Q\le\lambda^2\}}v\|
        &\le C_\kappa\lambda^\kappa
                      (\|v\|+\|\bar H v\|)
        \quad (v\in\mathcal H_>\cap\operatorname{Dom}\bar H,\
                            0<\lambda\le1).                         \tag{1}
 \end{split}
$$
故 [法向抛物线式 (7)](oscillator.md#法向抛物线) 在 $\mathcal H_<$ 上直接对 $H$ 成立。第二式也可无损换为 $C_\kappa\lambda^\kappa(\|v\|+\sqrt{h(v)})$，见末段。

## 零能极限

记 $P=\mathbf1_{[0,\kappa]}(T)$。对 $v=Pv$ 有 $L_- v=0$，因为 [谱带平移 (5)](oscillator.md#有限谱带上的作用) 后谱在负半轴。因此
$$
                  (T-iD)v=Qv .
$$
令 $v_t=U_t e^{-tT}v$，实际只需 $t<0$。由低谱带上 $T,D,Q$ 的范数界可强微分，
$$
              \dot v_t=-e^{2t}Qv_t,\qquad
              \bar h(v_t)\le
                    \kappa e^{2t(1-\kappa)}\|v\|^2 .                 \tag{2}
$$
第二式先用齐次性，再用 $\bar h\le k$。在 $Q$ 的任一有界谱带上解第一式得到
$$
                      v_t=\exp((1-e^{2t})Q/2)v
$$
的局部谱恒等式。这样在 $t\to-\infty$ 时能量趋零，但每个有界正长度段仍保留同一向量的数据。

令 $f\in C_c^\infty(\mathbb R)$，$w\in\mathcal V$。$g_t(r)=f(r)\exp(-(1-e^{2t})r/2)$ 具有一致紧支及全部光滑界。按 [差型公式 (3)](oscillator.md#平均)，并用 $W_c$ 在 $\mathcal V$ 上的线性范数上盖作 Fourier 反演，
$$
  l(f(Q)v,w)=l(g_t(Q)v_t,w)=l(v_t,\overline{g_t}(Q)w)
                               \longrightarrow0.                     \tag{3}
$$
确实 $\|\overline{g_t}(Q)w\|_{\mathcal V}$ 一致有界。左边不依赖 $t$，故为零。

取 $\chi\in C_c^\infty$，在零附近等于一。$\chi(Q/n)$ 在 $\mathcal V$ 强趋于恒等，由 $W_c$ 的强连续性及 Fourier 反演。$Q^j v\in\mathcal C_{\rm fin}\subset\mathcal V$，故在 (3) 取 $f(r)=r^j\chi(r/n)$ 并送 $n\to\infty$，再用 $\mathcal V$ 在 $\mathcal E$ 中稠密，得
$$
                  l(u,w)=0\qquad(u\in\mathcal S,\ w\in\mathcal E).
                                                                         \tag{4}
$$

## 约化性

$\mathcal S$ 对 $Q$ 不变。它还对 $D$、$T$ 不变，先用 $Dv=-i(T-Q)v$、$Tv=PTv$，再对 $Q^jv$ 用 $i[D,Q]=2Q$、$i[T,Q]=2D$ 递推。所有向量均在 $\mathcal C_{\rm fin}$，故这里可用算子等式。由 $\bar H=T-Q/2$ 同样得 $\bar H$ 不变。按 [解析向量界 (6)](oscillator.md#有限谱带上的作用)，每个对应酉群在一个共同的零邻域内保持 $\mathcal H_<$，再由群律知全实轴都保持。因此得到 $T,\bar H,Q,D$ 的约化性。

为将 (4) 传到闭包，$\mathcal S$ 在 $\mathcal H_<\cap\mathcal E$ 中按 $\bar H$ 型范数稠密。具体地，该范数的闭包仍对 $e^{is\bar H}$ 不变，因为 (6) 在幂级数每一项上再作用一次 $\bar H$ 仍有共同的正收敛半径，而该酉群保持型范数。于是 $e^{-\epsilon\bar H^2}\mathcal S$ 也在此闭包内，可用 Gaussian Fourier 积分。先以 $\mathcal S$ 在 Hilbert 范数逼近，再用 $e^{-\epsilon\bar H^2}$ 平滑到型范数，最后送 $\epsilon\downarrow0$，即得所需稠密性。由可比性，(4) 推出 $l$ 在第一变量属于 $\mathcal H_<\cap\mathcal E$ 时为零。故 $h$ 也在两空间正交分解，且在第一空间等于 $\bar h$。闭型唯一性给 (1) 的第一行。

## 正交补的短长度上界

对 $u\in\mathcal H_>\cap\mathcal V$，$k(u)\ge\kappa\|u\|^2$。将 $U_t u$ 代入，取 $e^{2t}=1/(2x)$，得
$$
         \kappa\|u\|^2\le (2x)^{-1}\bar h(u)+x q(u)
                    \qquad(x>0).                                    \tag{5}
$$
对实 Schwartz 函数 $f$ 和 $v\in\mathcal V$ 有
$$
    \bar h(f(Q)v)=\Re\bar h(v,f(Q)^2v)+
                     2\|\sqrt Q\, f'(Q)v\|^2 .                       \tag{6}
$$
确实由 [饱和式 (2)](oscillator.md#条件) 对 $\bar h$ 的版本，及 $W_r^*D W_r=D+2rQ$，在 $\mathcal V$ 上
$$
       [W_r,[\bar H,W_c]]=-4rc\,W_{r+c}Q .
$$
此处只读作型等式。$D$ 的共轭式可从 (2) 对两次 $W$ 作差直接得到。分别将 $W_r,W_c$ 对 $f$ 的 Fourier 系数积分得到 (6)，各项因 $W_c$ 的图空间线性上盖绝对可积。

先取 $v\in\mathcal H_>\cap\operatorname{Dom}\bar H$，$F(x)=\|e^{-xQ}v\|^2$。在 (6) 使用正半轴为 $e^{-x r}$ 的实 Schwartz 函数。即使 $v$ 未知在 $\mathcal V$，该式仍成立。可先取 $v\in\mathcal C_{\rm fin}$，再按 $\bar H$ 的算子图范数逼近。后者的稠密性由 [解析向量界](oscillator.md#有限谱带上的作用) 及上一段对 $e^{-\epsilon\bar H^2}$ 的同一论证，改用 $\bar H$ 算子图范数即可。由 (6) 应用于差向量，$\sqrt{\bar H}e^{-xQ}v$ 也随之闭合。代入 (5)，并用 $F'(x)=-2q(e^{-xQ}v)$ 得
$$
        \kappa F(x)\le
        \frac{\|\bar H v\|\,\|v\|}{2x}-x F'(x).
$$
对 $x\ge1$ 积分 $(x^\kappa F(x))'$，因 $\kappa<1$ 得
$$
         F(x)\le x^{-\kappa}
              \left(\|v\|^2+
                    \frac{\|\bar H v\|\,\|v\|}{2(1-\kappa)}\right).
$$
取 $x=\lambda^{-2}$ 得 (1) 的第二行。

## 只需半阶域

对 $\bar H$ 的 $[0,1]$ 谱带，直接用上式。对 $v_j=\mathbf1_{[2^j,2^{j+1})}(\bar H)v$，$j\ge0$，先取 $t=-(j/2)\log 2$，将 $U_t v_j$ 的 $\bar H$ 谱移入 $[1,2]$。其 $Q$ 阈值同时变成 $2^j\lambda^2$。故
$$
      \|\mathbf1_{\{Q\le\lambda^2\}}v_j\|
         \le C_\kappa\lambda^\kappa 2^{j\kappa/2}\|v_j\|,
$$
当 $2^j\lambda^2>1$ 也成立。给最低谱带选 $[0,1)$ 以免重计。由 $\sum_{j\ge0}2^{-j(1-\kappa)}<\infty$ 作 Cauchy–Schwarz 即得
$$
    \boxed{\displaystyle
       \|\mathbf1_{\{Q\le\lambda^2\}}v\|
          \le C'_\kappa \lambda^\kappa(\|v\|+\sqrt{h(v)})
            \qquad(v\in\mathcal E\cap\mathcal H_>).}                  \tag{7}
$$
