# 长度零端的质量型商

Lacia。固定题定模型的一份 [02 磁权概率](../../20261211-ising-c4-02-entropy/weight.md)，$d=1/2+\delta$，$0<\delta<1/4$。采用[共同磁波](../light/mellin.md#记号及结论)、02 [内部质量型 (1)–(4)](../../20261211-ising-c4-02-entropy/review/internal.md)、[真实长度](../../20261211-ising-c4-02-entropy/review/orbit.md)、08 [联络型 (4)–(6)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)、t16x [任意试腿 (1)](../../20261211-ising-kac-fold/generator/central.md#结论)及其候选输入。工作在真实奇扇区的直积分。以下把所有磁系数为一时的障碍分成一个内部振子问题与一个边界伸缩问题，不要求角联络有自伴实现。

## 商与判据

设 $\mathcal H$ 为内部 Hilbert 空间，$M$ 是质量，$\Lambda$ 是真实长度，$V=\operatorname{Dom}M$，图内积为
$$
         (v,w)_V=\langle v,w\rangle+\langle Mv,Mw\rangle .
$$
令 $V_0$ 为长度支在 $(0,\infty)$ 内紧段的 $V$ 向量在图上的闭包。令 $B=V\ominus_V V_0$，$\Pi$ 为到 $B$ 的图投影。以 $D_t$ 表放大长度 $e^t$ 倍的几何酉，即
$$
      \Lambda D_t=e^t D_t\Lambda,\qquad M D_t=e^{-t}D_t M .
$$
据此 $D_t$ 保持 $V_0$，在 $V$ 上为强连续群，在 $t\ge0$ 时收缩。令
$$
    T_t=\Pi D_t|_B,\qquad
    \lambda_0=\inf_{0\ne v\in V_0\cap\operatorname{Dom}\Lambda}
               \frac{\|Mv\|^2+\|\Lambda v\|^2}{2\|v\|^2} .
$$
这里用**内部**振子底，未把 $V$ 上的全部试腿取入下确界。$T_t$ 表示商群，$T_tT_s=T_{t+s}$，伴随在 $B$ 的图内积下取。记 $u=J[(1+m^2)^{-1}]$，$\Phi=J1$ 按图泛函读。则
$$
          u\in B,\qquad T_t^*u=e^{-\delta t}u .                     \tag{1}
$$
若下列两项都成立，便有某个固定阶 $j$ 的磁系数 $c_j$ 在这份磁权支撑上不恒为一。

* $\lambda_0>\delta$。
* 存在 $v\in B$，$(u,v)_V\ne0$，满足
$$
             \sup_{n\in\mathbb N}e^{\delta n}\|T_n v\|_V<\infty .
                                                                    \tag{2}
$$

特别地，第二项在 $\ker(T_1-e^{-\delta})$ 和 $u$ 不正交时成立。若 $T_1$ 正常，可直接取 $v=u$。还可允许试腿随 $n$ 变化，精确版本见 (7)。本页没有假定 (1) 自动给出 (2)。

为证 (1)，先用 [02 磁标量支撑 (5)](../../20261211-ising-c4-02-entropy/scalar.md#支撑) 将 $\Phi$ 在 $V^*$ 中以长度趋零的向量逼近。例如 $J e^{-l^2m^2}$ 的参考长度波按 (3) 为常数乘 $l^{-2\delta} R^{\delta-1/2} e^{-R^2/(4l^2)}$，在每一固定长度以外的普通范数趋零。它又在 $V^*$ 趋于 $\Phi$，由 $m^{2\delta-1}dm$ 的谱权和支配收敛。因此 $(u,V_0)_V=0$。在对数质量 $x$ 的 Lebesgue 表示，$\Phi=\sqrt{c_\delta}e^{\delta x}\mathbf e$，$D_t$ 把波 $f(x)$ 换为 $f(x+t)$。故 $(u,D_t v)_V=e^{-\delta t}(u,v)_V$，如所需。

## 内部振子给出的衰减

对 $f=f(\Lambda)$，实光滑并在零附近为常数、在远端消失，二次型公式给
$$
     \|M f w\|^2
           =\Re\langle Mw,M f^2 w\rangle+\|f' w\|^2 ,
                       \qquad w\in V .                              \tag{3}
$$
也允许下面的 Gaussian。说明域。先在共同 $\Lambda,M$ 图上用 $\Lambda^2$ 的酉作 Fourier 反演，二重对易子是乘子，故按链式得 (3)。对 $w\in V_0$ 只须在内紧长度带上使用，再按图逼近。对 $V$ 的推广也可按下面方法直接作。对 $0\le f\le1$，取 $\theta=\arcsin(f/2)$，由 (3) 对应的相位共轭及非负判别式
$$
      \|M e^{\pm i\theta}w\|
                      \le\|Mw\|+\|\theta' w\|.
$$
因 $f=2\sin\theta$，得到
$$
                 \|M f w\|\le 2\|M w\|+2\|f'w\| .                 \tag{4}
$$
上盖足以从共同图稠密性传到 $V$。全轴 Gaussian 可在 $\Lambda^2$ 的负半轴光滑延拓，先在共同图用 Schwartz 反演。相位会多一个常数，用相位减一即可。相同方法给出 $V_0$ 在这些乘子下的不变性。

若 $0<\kappa<\min(1,\lambda_0)$，则有
$$
 \boxed{\quad
       \|\mathbf1_{\Lambda\le e^{-t}}w\|
                      \le C_\kappa e^{-\kappa t}\|w\|_V
                    \qquad(t\ge0,\ w\in V_0).
        \quad}                                                      \tag{5}
$$
令 $G_t=e^{-e^{2t}\Lambda^2/2}$、$E(t)=\|G_t w\|^2$。在内部振子不等式中代 $D_t G_t w$ 再乘以 $e^{2t}$，有
$$
 \begin{aligned}
       2\lambda_0 e^{2t}E(t)
           &\le \|M G_t w\|^2+e^{4t}\|\Lambda G_t w\|^2\\
           &=\Re\langle Mw,M G_t^2w\rangle-e^{2t}E'(t).
 \end{aligned}
$$
末行用 (3)。因 $|(G_t^2)'|\le C e^t G_t$，这里的撇号指长度导数，按 (4) 得
$$
      E'(t)+2\kappa E(t)\le C_\kappa e^{-2t}\|Mw\|^2 .
$$
用了 Young 不等式与 $\kappa<\lambda_0$。对 $t$ 积分，$\kappa<1$ 即给 (5)。若 $V_0=0$ 可略去此步。

## 提升边界试腿

对 $v\in B$ 写
$$
       D_n v=T_n v+
          \sum_{j=0}^{n-1}D_{n-1-j}(1-\Pi)D_1 T_jv .
$$
这是商群关系逐次展开，每个余项在 $V_0$。在长度不超过一处取普通范数，用 (5) 得
$$
 \boxed{\quad
     \|\mathbf1_{\Lambda\le e^{-n}}v\|
        \le C_\kappa\sum_{j=0}^n
                          e^{-\kappa(n-j)}\|T_jv\|_V .
       \quad}                                                       \tag{6}
$$
设全一假设成立，即每个固定正整数 $j$ 都有 $c_j=1$ 于所取磁权支撑。用 t16x 任意试腿估计取 $p=0,s=1$，先逐条应用，再对中心积分。因为 $\int h_X(e^n)^2 d\pi(X)=e^{2\delta n}$，Cauchy 给
$$
          |(u,v)_V|
           \le o(1)e^{\delta n}\|\mathbf1_{\Lambda\le e^{-n}}v\|
                           + C e^{-cn}\|v\|_V ,
$$
其中 $c>0$ 和 $o(1)$ 与 $v$ 无关。选 $\delta<\kappa<\min(1,\lambda_0)$。由 (6)，只要有一列 $n\to\infty$ 与 $v_n\in B$ 满足
$$
    \inf_n |(u,v_n)_V|>0,\qquad \sup_n\|v_n\|_V<\infty,\qquad
    \sup_n\sum_{j=0}^n e^{-(\kappa-\delta)(n-j)}
                            e^{\delta j}\|T_jv_n\|_V<\infty ,       \tag{7}
$$
即有矛盾。(2) 可用常列。

**反面。** 若 $\lambda_0>\delta$ 且全一成立，$u$ 必属于
$$
          \overline{\operatorname{Ran}(T_1^*-e^{-\delta})}
                   \quad\text{于 } B .
$$
确实 $\ker(T_1-e^{-\delta})$ 与 $u$ 正交。这个要求允许非正规算子中的广义特征向量或非闭值域。若 $e^{-\delta}$ 是 $T_1^*$ 的孤立一阶极点，值域闭且与核直和，故也能排除全一。此处只对一个商算子讨论，未要求完整角铅笔有亚纯逆。
