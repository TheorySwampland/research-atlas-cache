# 可积轨道上的加权次序恰好检测严格维数降落

在单条实际切线 $X$ 上假设[剪切与有限变差 (5)](flux.md#轨道的有限变差)，即
$$
       \int_0^\infty v_X(t)\,\frac{dt}{t}<\infty,\qquad
                v_X(t)=\sqrt{t^6\langle\Theta(0)\Theta(te_1)\rangle_X}.
$$
采用该稿、10 的[加权判据 (1)–(4)](../../../20261211-ising-c4-10-replica-coupling/boundary/weight.md)及其上游候选输入。记 $\lambda_-,\lambda_+$ 为两端磁维数。下述条件等价。

* 在本条 $X$ 上存在 10 加权判据的权及有限比较常数，使[加权次序 (2)](../../../20261211-ising-c4-10-replica-coupling/boundary/weight.md#判据)成立。系数取 $a=3/4$。
* $X$ 本身有尺度律，或 $\lambda_->\lambda_+$。

必要性由 10 的正泛函端点论证得出，因正测度的内部质量恰是两端维数之差，内部质量为零则 $X$ 固定。下面证明充分性。若原来就是固定点，则由 $\lambda_X=\lambda_\pm$ 及 $\Theta=0$ 得
$A_a(f)=(a-\lambda_-)j_f(0)+\lambda_+j_f(\infty)$。以下假定两端维数之差 $\delta_0>0$。

## 选定一份慢权

记 $M_X$ 如[探针归一 (2)](flux.md#局部探针的归一)，
$$
              u_n=\sup_{2^n\le t\le2^{n+1}}M_X(t).
$$
由[球面恢复 (2)](shell.md)及[卷积比较 (3)](flux.md)，$\sum_{n\in\mathbb Z}u_n<\infty$。可选一列对称、依 $|n|$ 不增、严格正且趋于零的 $\omega_n$，使
$$
                         \sum_n u_n/\omega_n<\infty.               \tag{1}
$$
例如依次选择 $N_l$ 使 $|n|\ge N_l$ 的尾和至多 $2^{-2l}$，在 $N_l\le |n|<N_{l+1}$ 上取 $2^{-l}$，中央取一。权只依赖切线。任意给定的慢权还可先取与这份权的较大者。

令 $w(t)=j_f(t)-j_g(t)$，$R(t)=R^\Theta_t(E_f)-R^\Theta_t(E_g)$。以 $C_0>0$ 作比较常数，假设前件
$$
               \inf_{t>0}(w(t)-C_0 H_t(f,g))>0                    \tag{2}
$$
在上述 $\omega$ 下成立。于是 $w(0),w(\infty)>0$。只用 $t=1$ 处的 (2)、[探针归一 (2)](flux.md#局部探针的归一)和[高度导数探针 (7)](../../../20261211-ising-c4-10-replica-coupling/boundary/probe.md#高度导数一并受控)，即有
$$
 \begin{aligned}
    \int_0^\infty |R(t)|\,\frac{dt}{t}
         &\le C \left(\sup_n u_n/\omega_n\right)\frac{w(1)}{C_0},\\
    \sup_{2^n\le t\le2^{n+1}} |w(t)-w(1)|
         &\le C\frac{w(1)}{C_0\omega_n}.
 \end{aligned}                                                       \tag{3}
$$
第二行用从一至目标高度的所有档上 $\omega_j\ge\omega_n$。若 $n=-1$ 亦按同一估计。又 $|k_X(t)|\le C M_X(t)$，故
$$
      \left|\int_0^\infty k_X(t)w(t)\,\frac{dt}{t}
                              -\delta_0 w(1)\right|
            \le C\left(\sum_n u_n/\omega_n\right)\frac{w(1)}{C_0} .  \tag{4}
$$
这里用到 $\dot\lambda_X=-k_X$ 及 $\int k_X\,d\log t=\delta_0$，无需 $k_X$ 单独有符号。

## 全高度求和

对[10 全高度式 (5)](../../../20261211-ising-c4-10-replica-coupling/boundary/flux.md#实源)分部积分，得
$$
 \begin{aligned}
       A_a(f)-A_a(g)
          &=(a-\lambda_-)w(0)+\lambda_+ w(\infty)
               +\int_0^\infty (R(t)+k_X(t)w(t))\frac{dt}{t}\\
          &\ge (a-\lambda_-)w(0)+\lambda_+ w(\infty)
                       +(\delta_0-C_X'/C_0)w(1).
 \end{aligned}                                                       \tag{5}
$$
取 $C_0>C_X'/\delta_0$ 即足够。所有常数与当前两枚源无关。这里只要 $a\ge\lambda_-$，亦不要求固定弱度以外另有两团远隔条件。

若 $\delta_0=0$，此法失去内部的正项。无法单靠慢权把 $w(1)$ 用两端的正值一致上盖。更根本地，必要性已经指出，若存在非常值而等端维数的可积轨道，则任何这类次序在该轨道上都必须失败。因而在可积轨道上，剩余的次序问题正是排除非固定轨道的反向或等端磁维数。本文没有把这个次序作为已知事实。
