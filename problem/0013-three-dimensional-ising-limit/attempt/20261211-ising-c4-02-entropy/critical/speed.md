# 平面极限中的推进方向和能量速度

Lacia，ising-max-02。沿用[光向平面 (1)](plane.md)（c3129a1c）、02 [速度 (1)–(4)][speed]（caad38865358）、t16y [联合限制 (1)–(7)][entire]、t16x [角能量 (1)–(6)][boost]（7122bf36891e）、12 [偏差比较 (1)][compare]（0e262d1b5a22）、t16w [伸缩与三角子群 (2)–(3)][tri]及[全零谱族][band]（0b2cf60371d2）。保留题定模型及各自候选前提。以下取同一逆权伸缩直积分。结论用到这份伸缩酉，未要求每条切线分别对伸缩不变。

## 两份谱族

取 $L=P$ 或 $L=P^\circ$，按下表配对。

| $L$ | $\mathbf1_{L\le l}$ | 内部算子 $A$ | $\mathbf1_{A\le r}$ 的像 |
| --- | --- | --- | --- |
| $P$ | $P_l$ | $\Lambda$ | $L_r$ |
| $P^\circ$ | $Z_l=P_l-p_l$ | $\Lambda^\circ$ | $N_r$ |

$L_r,N_r$ 见[质量波 (1)–(2)](wave.md)。内部第二行的右连续与正轴无原子由第一行及 $z_r$ 范数连续得出，$\Lambda=0$ 无真质量。$B=\infty$ 时两者相同。若 $B<\infty$，$z_r/\|z_r\|$ 在 $r\to\infty$ 时弱趋零，由投影相容和 $\|z_r\|=\sqrt B r^\delta$ 即得，故 $N_r$ 的并稠密。两份 $A$ 均随内部伸缩按长度换单位。物理第二行谱族用全零谱族稿，或由[余弦混合 (2)](../outgoing/cancel.md)给其并稠密。

用 $D_i^L,V_0^L,\mathbf V^L$ 表 $L$ 的推进和能量速度，规范为
$$
       [iK_i,f(\log L)]=f'(\log L)D_i^L,\qquad
       [f(\sqrt L),[H_u,f(\sqrt L)]]
                         =2 f'(\sqrt L)^2 V_u^L ,
$$
$f$ 光滑紧支，第二式按型读取，$H_u=u^0 E-\mathbf u\cdot\mathbf p$ 是未来因果平移生成元。两份均有
$$
      \boxed{\quad |D^L|\le1,\qquad
        |D^L-4\mathbf V^L|\le1-4V_0^L
                          \le \tfrac52(1-|D^L|^2).\quad}             \tag{1}
$$

核对第二行的可用性。实 Lorentz 变换、旋转、空间反射、逆权伸缩保持系数全零，单向能量平方根余弦及 t16y 的矩阵整乘子也保持它。后两类只须在每一固定阶作 Taylor 卷积，见[余弦混合 (3) 前](../outgoing/cancel.md)和 t16w [标量稿的中心标签][scalar]。矩阵满秩时可先推进到时间轴，退化时用普通因果余弦，$J_0$ 用余弦平均。因此在 $Z_l$ 的同一个物理波上，所有原先的**上端**传播预算均保留。用速度稿的 Bernstein 和群乘积证明给第二行的五份强对易速度。联合限制稿在 (5)–(7) 只用上盖，不用 $Z_l$ 在单轴的增长率精确取等。角能量稿 (1) 是对整个 $P_l$ 的上盖，其 (2) 证明的相位试腿用现在的 $\sqrt{P^\circ}$，仍支在 $Z_l$，因而可用同一上盖。开带内的磨光先作时间余弦，再取普通角，再乘本谱族内支窗，正是该稿末段的稠密性。于是 12 的联合谱代数给 (1)。这里不称 $P^\circ$ 是各根实轴的共同谱交。

## 平面强极限

在[平面稿](plane.md)的 $(H,Y)$ 上令
$$
     G=\lambda_{\max}\begin{pmatrix}
                 H^2&HY\\HY&Y^2+A^2
                \end{pmatrix},\qquad
       u=(u_1,u_2)^t,\quad |u|=1
$$
其中 $u$ 是这枚实矩阵的最大本征值所对应的单位列，按 $A$ 的谱演算读取。几乎处处最大本征值单重，下列式子不依赖符号。写 $\mathcal W_R=\mathcal F\mathcal T_R$。那么
$$
   \boxed{\begin{aligned}
     \mathcal W_R D^L \mathcal W_R^*
             &\longrightarrow D_*=(1-2u_1^2,\,2u_1u_2),\\
     4\mathcal W_R (V_0^L,\mathbf V^L)\mathcal W_R^*
             &\longrightarrow (1,D_*)\qquad\text{强}.
   \end{aligned}}                                                     \tag{2}
$$
这给 $|D_*|=1$，并给出具体方向，允许 $P$ 与 $P^\circ$ 的读数不同。两个算子各自的 $D^L$ 在原空间的模是否恒一仍待证。

由平面稿 (1) 分别得 $L/R\to G$ 的谱演算，以下均在 $\mathcal W_R$ 下。对 $f\in C_c^\infty(\mathbb R)$，$f(\log(L/R))$ 和 $f'(\log(L/R))$ 的强极限为对应 $G$ 的函数。保留两份在这个换元下有有限导数的群。

第一份是 $\mathscr U_s U_{-s}$。它使 $b$ 不动，故 $x=R\log(b/R)$ 不动。在适配标架为 $k$ 的酉伸缩配内部伸缩，反厄米导数是 $\mathscr D_{\rm int}+\tfrac12+k\partial_k$，不依赖 $R$。在 $(H,Y)$ 表示里其共轭把 $Y,A$ 同时换成 $e^{-s}Y,e^{-s}A$。原空间里，$\mathscr U_s L\mathscr U_s^*=e^{-s}L$，故对此群求交换子给
$$
             f'(\log(L/R))(-1-D_1^L).
$$
与两枚生成元域测试配对取极限，左边的群导数可移到测试上。对极限算子求导给
$$
              f'(\log G)(-2+H\partial_H\log G).
$$
因为 $\sqrt G$ 在 $(H,Y,A)$ 同次，且最大本征值几乎处处单重。导数受 $2\|f'\|_\infty$ 支配，也可直接按两列的伸缩夹逼。由稠密性和 (1) 得
$$
     \mathcal W_R D_1^L\mathcal W_R^*
                  \rightharpoonup 1-H\partial_H\log G .
$$
这里及下文可先在任一正紧 $G$ 段上取 $f'=1$，移槽另一端强收敛，最后穷尽，因 $G>0$ 几乎处处。

第二份是保持 $a$ 的零旋转，取使动量乘子在群共轭下按
$$
           (a,b,k)\mapsto(a,b-sk+s^2a,k-2sa)
$$
改变的号。横向推进的系数是一，普通转动部分和 $L$ 交换。确实横推进使 $E,k$ 的导数为 $-k,-E$，再加使 $p_1,k$ 导数为 $k,-p_1$ 的转动。对 $f(\log(L/R))$ 得交换子 $f' D_2^L$。可在群光滑测试上相加，再按有界交换子延拓。对紧 $x,k$、质量有界、静止角有限的光滑外波，生成元换到平面前的 $x,k$ 表示后为
$$
        -\frac{Rk}{b}\partial_x - 2a\partial_k
                   + O(M|S|/b)
                \ \longrightarrow\ -k\partial_x .
$$
最后一项是适配标架的纯虚乘子。可由保持 $b$ 的零旋转无角相位，加两份普通转动的相位得到，后者由 03 [角律 (1) 后][law]为模 $M|S|/(2b)$。该稠密表上的生成元收敛为普通范数收敛。Fourier 后极限导数为 $H\partial_Y$。同样把导数移到两侧测试，再在极限上求导得
$$
     \mathcal W_R D_2^L\mathcal W_R^*
                  \rightharpoonup H\partial_Y\log G .
$$
并未将静止角截断穿过长度。极限导数算符只作用于外变量，用紧支测试或其 Fourier 的一次图逼近即可。

最后由对称矩阵的一阶微分，
$$
   H\partial_H\log G=2u_1^2,\qquad
   H\partial_Y\log G=2u_1u_2 .
$$
确实 $G=(Hu_1+Yu_2)^2+A^2u_2^2$，且 $H(Hu_1+Yu_2)=Gu_1$。两个弱极限合成等距列，原两项合成收缩列，故是强极限。再用 (1) 即得 (2)。

**适用范围。** 横向速度的弱极限对原 $P$ 逐切线也成立。第一份导数消去的是纵动量上的高速平移，它用到了实际切线族上的伸缩酉。没有将该步直接用于单独一枚随尺度变化的切线。

[speed]: ../front/velocity.md
[entire]: ../../20261211-scale-rigidity/sphere/velocity.md
[boost]: ../../20261211-ising-kac-fold/mellin/boost.md
[compare]: ../../20261212-ising-12-scale-flow/combination.md
[tri]: ../../20261211-conformal-locality/disk/survival.md
[band]: ../../20261211-conformal-locality/disk/band.md
[scalar]: ../../20261211-conformal-locality/disk/scalar.md
[law]: ../../20261211-ising-c4-03-even-channel/shell/law.md
