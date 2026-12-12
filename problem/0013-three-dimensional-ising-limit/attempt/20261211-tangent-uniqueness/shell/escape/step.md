# 固定参照旁的实际一步

采用[速度上盖](weight.md)设定。
用 $B_X$ 把 $\mathbb R^m$ 与 $M_X$ 等距识别，因此下文 $p$ 和 $F(Z)$ 取值于 $M_X$，$B_X=I$。
在该固定内积下令
$$
             \langle w,\mathcal C_X(v,u)\rangle=C_X(w,v,u),
             \qquad P_X(v)=\tfrac13 C_X(v,v,v) .
$$
这是三次多项式与其梯度 $\nabla P_X(v)=\mathcal C_X(v,v)$。
$C_X$ 是[共振稿 (2)](../../../20261211-conformal-locality/choice/spectrum/resonance.md)的三点型。
下文不假定它非零。
令 $\tau=\log2$、$\kappa=2\pi\tau$。
对 $t\to\infty$、$\mu(t),Z\to X$ 的任意列，记
$$
           y=p(t)-F(Z),\qquad E=|y|^2+t^{-3} .
$$
在共形端候选输入下，两个方向 $\sigma=\pm1$ 都有
$$
 \boxed{\displaystyle
  p(t+\sigma\tau)-p(t)
       =\sigma\kappa\,\mathcal C_X(y,y)+o(E).}                       \tag{1}
$$
另有
$$
 \mathcal C_X(y,y)=o(E)\quad\Longrightarrow\quad H(t)=o(E).         \tag{2}
$$
所有输入只需在[相邻原格稿](../../../20261211-conformal-locality/choice/drift/normal/window.md)的短窗口上成立。
(1) 对**任意**晚时刻及任意近参照成立，故参照可在以后若干步保持不变。

## 证明

沿子列使用[速度稿 (4)](weight.md)。
在相邻原格稿里取 $\epsilon_i=E_i$，得到两份极限态 $u,v$ 及原格相对参考切线的割线范数 $d_i$，满足
$$
    \frac{p(t_i+\tau)-p(t_i)}{E_i}\to\tau u,\qquad
         \frac{y_i}{d_i}\to v .
$$
有 $E_i\le C d_i$，且 $d_i\le C(E_i+|y_i|)$，否则 $E_i=o(d_i)$ 而 $v=0$，与该稿 (6) 后的非零性矛盾。
因此 $d_i^2/E_i$ 有界，可再取极限 $\lambda$。
按相邻原格稿 (5) 与[一步二次式 (1)](../../../20261211-conformal-locality/choice/beta/step.md)比较相同的无穷远坐标增量，对全体 $w\in M_X$ 有
$$
       \tau\langle w,u\rangle
                  =\lambda\kappa C_X(w,v,v) .
$$
这就给出 (1) 的正向式。
若仅使用[二维定号稿 (Q)](../../../20261211-conformal-locality/choice/drift/normal/sign.md)中较弱的二次输入，当 $E_i/d_i\to0$ 时上述比较仍成立。
当 $E_i/d_i$ 有正下界时，由相邻原格稿末段得 $H(t_i)=o(E_i)$、$u=0$，又有 $\lambda=0$，结论相同。
若 $\mathcal C_X(y_i,y_i)=o(E_i)$，得 $u=0$。
该稿 (2) 的非零性迫使 $H(t_i)/E_i\to0$，给 (2)。

对负向式，在 $t_i-\tau$ 用相同 $Z_i$ 作参照。
因[速度稿 (1)、(4)](weight.md)，坐标只变 $O(E_i)$，此处场仍趋于 $X$，尺度 $E$ 的比值趋一。
双线性给 $\mathcal C_X$ 的变化为 $o(E_i)$。
故可由正向式反向读出。
