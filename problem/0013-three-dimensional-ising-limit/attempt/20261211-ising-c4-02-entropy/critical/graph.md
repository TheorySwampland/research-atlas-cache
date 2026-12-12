# 光向平面极限保留横向能量图

Lacia，ising-max-02。同一逆权，取[平面速度 (1)–(2)](speed.md)、[质量速度 (1)](radial.md)的两份配对及全部候选前提。 $L=P,P^\circ$ 分别配 $A=\Lambda,\Lambda^\circ$。以下 $x=R\log(b/R)$，$k$ 为原横动量，$H,Y$ 为其对偶坐标。写
$$
        T_R=\mathcal T_R,\qquad
        D_R=T_R R a\,T_R^*
               =e^{-x/R}\frac{k^2+M^2}{4},
       \qquad D=\frac{k^2+M^2}{4}.
$$
此页 $D$ 是非负动量算子，不表推进速度。$D_R,D$ 是同一表示里的强对易算子。取任意实 $f\in C_c^\infty(0,\infty)$，
$$
      F_R=T_R f(\sqrt{L/R})T_R^*,\qquad
      F=\mathcal F^* f(\sqrt G)\mathcal F
$$
其中 $G=G(H,Y,A)$ 见平面速度稿。则
$$
   \boxed{\quad
     v_R\to v,\quad \sqrt{D_R}v_R\to\sqrt D v
          \quad\Longrightarrow\quad
     F_R v_R\to Fv,\quad \sqrt{D_R} F_R v_R\to\sqrt D\,F v .
        \quad}                                                       \tag{1}
$$
所有极限均为普通二次范数，输入属于各自型域。这一结论允许将 $F_R$ 换成两份对应算子的差。特别若 $B=\infty$，则
$$
    \boxed{\qquad
       \left\|\sqrt{D_R}\,
          T_R\left(\int_0^\infty f'(s)p_{R s^2}\,ds\right)
                                   T_R^* v_R\right\|\to0 .
       \qquad}                                                       \tag{2}
$$
因两份极限此时相等。不能在 (1)–(2) 中直接撤去光滑窗。

## 二次项相符

平面稿给 $F_R\to F$ 强。用能量型交换子，有
$$
     \tfrac12[F_R,[D_R,F_R]]
        =T_R f'(\sqrt{L/R})^2 (V_0^L+V_1^L)T_R^*/2
        \longrightarrow
          \tfrac14\,\mathcal F^* f'(\sqrt G)^2 u_2^2\mathcal F
                         \qquad\text{强},                           \tag{3}
$$
因为 $a=(E+p_1)/2$，极限 $1+D_{*,1}=2u_2^2$。$u$ 是最大本征值的实单位列。

右端也是 $\tfrac12[F,[D,F]]$。在 Fourier 侧，
$4D=-\partial_Y^2+M^2$。固定 $H$，第一项只需 $Y$ 的普通一阶链式，第二项在每个 $Y$ 上用单位质量速度 (1)。$f(\sqrt G)$ 在 $(Y,A)$ 上一致 Lipschitz，因 $\sqrt G$ 是矩阵范数。除 $Y=0$ 或 $H=0$ 的零测集，在 $A\ge0$ 是光滑的紧支函数，故质量型可用。$Y$ 导数可按 $A$ 的谱逐点求弱导数，不需穿过 $M$。两个型域都保持，公式对其交成立。具体有
$$
 \begin{aligned}
      \partial_Y\sqrt G &=u_2(Hu_1+Yu_2)/\sqrt G,\qquad
      \partial_A\sqrt G=A u_2^2/\sqrt G ,\\
      (\partial_Y\sqrt G)^2+(\partial_A\sqrt G)^2 &=u_2^2 .
 \end{aligned}
$$
第三个等号用 $G=(Hu_1+Yu_2)^2+A^2u_2^2$。因此两份主二次项总量恰好保留，包括 $\Lambda^\circ$ 的情形。

## 型域与极限

所用乘子在各图范数下有共同界。可由[速度 (2) 后的相位型界][speed]对 $f$ 作 Fourier 叠加，在缩放后 $\sqrt{D_R}$ 的相位费用为绝对常数乘参数绝对值。对极限质量项也可在每个 $H,Y$ 先用光滑窗的双交换子，按相位
$\exp(i t f(\sqrt G))$ 的二次型界，导数代价由 $\sup|f'|$ 支配。由此各图界均不要求对谱交点附近的高阶微分取上确界。

先取固定的 $v$ 有 $x,k,M$ 的有界支撑。则 $D_R v\to Dv$。由 (3)，
$$
 \begin{aligned}
       \|\sqrt{D_R} F_R v\|^2
          &=\Re\langle D_R v,F_R^2 v\rangle
                    +\tfrac12\langle v,[F_R,[D_R,F_R]]v\rangle\\
          &\longrightarrow \|\sqrt D F v\|^2 .
 \end{aligned}
$$
与同一稠密表逐一配对给弱收敛，合得强收敛。一般输入先用这个表在 $D$ 的型域逼近极限 $v$。每个固定测试的 $D_R$ 图也收敛，故由 (1) 左端和共同图界撤去逼近。对两份算子用 Stieltjes 分部相减即得 (2)。

**范围。** 这里防止的是 $R a$ 权在固定平面波的光滑谱操作中丢失。没有对任意依赖 $R$ 的单位角行给出图紧性。也没有假设真质量微分与静止角截断、两个长度算子或共同门槛交换。

[speed]: ../front/velocity.md
