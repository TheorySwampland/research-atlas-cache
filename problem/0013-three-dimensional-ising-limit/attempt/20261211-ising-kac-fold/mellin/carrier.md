# 横向平移后的能量图、速度和带内积分

Lacia，t16x。取[单向极限 (1)–(5)](ray.md)的题定模型及候选输入，另引用 t16y [横移截距 (1)][intercept]，不要求整未来锥标准。第一节的能量图论证与 t178、t17x 独立同得。后面保留固定谱窗内的未归一积分。

选光轴 $n$，令
$$
  x=k/(2\sqrt b),\quad D_x=-i\partial_x,\quad
  b=(E-\mathbf p\cdot n)/2,\quad E=x^2+b+M^2/(4b),\quad
  \mathcal O=\mathbf1_{0<M<2b}\mathcal H .
$$
本页 $L=2Z=2\sqrt P$，$R=2\sqrt{Q_n}=\sqrt{D_x^2+4b\Lambda^2}$，$B_T=e^{i\sigma Tx}$，$\sigma=\pm1$，$T>0$。取任意 $v\in\mathcal O$。用 $A[T]=B_T^* A B_T$ 表示共轭。

## 强极限

有
$$
 \boxed{\begin{aligned}
   (D[T],4V_0[T],4\mathbf V[T])v
                         &\to (n,1,n)v,\\
   B_T^*e^{ir(L-T)}B_Tv  &\to e^{ir\sigma D_x}v
       \quad\text{在 }\operatorname{Dom}\sqrt E\text{ 图中}
                           \quad(v\in\operatorname{Dom}\sqrt E).
 \end{aligned}}                                                       \tag{1}
$$
图收敛允许 $r$ 趋于任一固定实数。

确实 t16y 截距给第二行的普通强收敛，用谱测度紧性也可取变化的 $r$。令 $v$ 在所示能量型域。$B_T$ 保持整个能量谱，与三份物理平移对易。由 02 [精确二次型 (2)][velocity]，
$$
    \sum_\pm \|\sqrt E B_T^* e^{\pm ir(L-T)} B_Tv\|^2
         =2\langle E\rangle_v+8r^2\langle V_0[T]\rangle_v
         \le 2\langle E\rangle_v+2r^2\|v\|^2 .
$$
极限两向量的能量之和恰到右端，按 $x$ 作 $\pm r$ 平移即可。分别下半连续强迫每份能量收敛，即为图强收敛。取 $r\ne0$ 得 $4V_0[T]\to1$ 强于该子空间。对 $b$ 的同一公式二次项用 $(V_0-\mathbf V\cdot n)/2$，而极限平移保持 $b$，故这一项趋零。由 $4|\mathbf V|\le4V_0\le1$ 和 12 [偏差比较 (1)][combine]即得首行，再以稠密性撤能量条件。

若 $F$ 是 Schwartz 函数，同样有 $F(L[T]-T)v\to F(\sigma D_x)v$ 的能量图收敛，按上式的至多线性图费作 Fourier 积分。推进方向 $h$ 任意时另有
$$
   \boxed{\quad \frac1T B_T^*[iK_h,F(L-T)]B_Tv
                    \ \longrightarrow\
                     \tfrac12 h\cdot n\, F'(\sigma D_x)v .
                           \quad}                                    \tag{2}
$$
这里允许普通 $v\in\mathcal O$。02 链式给左边
$B_T^* D_h(L/2T) F'(L-T) B_Tv$，再用普通强收敛和 (1)。右侧 $F'(\sigma D_x)v$ 仍属 $\mathcal O$。

## 不除以频宽的积分

取连续紧支 $G$，$0<c<C<\infty$。对 $v\in\mathcal O\cap\operatorname{Dom} K_n$ 有
$$
 \boxed{\qquad
    \lim_{T\to\infty}
      \int_{cT}^{CT}\|(1-D_n)^{1/2}G(L-t)B_t v\|^2\,dt=0 .
          \qquad}                                                     \tag{3}
$$
可将 $1-D_n$ 换成 $1-4\mathbf V\cdot n$，或换成 $|D-n|^2,\ 1-4V_0$。若去掉 $\mathcal O$ 限制，积分仍由 $C_{c,C,G}(\|v\|+\|K_nv\|)^2$ 控制。只用逐个 $t$ 的强收敛不能去掉宽度因子。

记 $U_s=e^{isK_n}$，$L_s=e^{-s/2}U_s L U_s^*$。取光滑有界阶跃函数 $F$，$F'\ge0$ 且光滑紧支。由[单向极限 (5)](ray.md)的有界链式，
$$
   F(L_{s_0}-T)-F(R-T)
       =\int_{s_0}^\infty
          \tfrac12(1-D_n(s))\,L_s F'(L_s-T)\,ds .                  \tag{4}
$$
$s_0$ 可为任意固定负数。先到有限上端用 $\log P$ 的链式，函数在 $\log P$ 的两端为常数，可在紧谱向量上用光滑截断再以有界导数撤去。各项为正，大端用单向极限 (1) 强收敛。因而右侧是总量至多 $\|F'\|_1$ 的正算子值测度。

取 $s_0=-2\log(C/c)$ 和 $T'=CT$ 代 (4) 中的 $T$。将整个测度共轭为 $B_{T'}^*(\,\cdot\,)B_{T'}$，则总量在 $\mathcal O_{s_0}=\{M<2e^{s_0}b\}$ 上强趋于零。对 $R$ 项，这是 $D_x,\Lambda,b$ 的联合演算。对 $L_{s_0}$ 项，由
$$
             U_s^* B_{T'}=B_{t}U_s^*,\qquad t=T'e^{s/2}
$$
及 $U_{s_0}^*\mathcal O_{s_0}\subset\mathcal O$ 得到同一极限 $F(\sigma D_x)$。具体 $U_s b U_s^*=e^s b$，$U_s D_x U_s^*=e^{s/2}D_x$，故 $U_s^*$ 移动波时把 $b$ 坐标乘以 $e^s$。下面采用分段来落实这一支撑条件。

先取 $v$ 支在 $M\le 2(1-\epsilon)b$，并缩短积分倍率使 $e^{s_0}>1-\epsilon$。记共轭后的测度为 $A_{T'}(ds)$，其总量在 $M<2e^{s_0}b$ 强趋零。对变化输入 $w(s)=U_s v$、$s_0\le s\le0$，需在整个区间使用相同上盖。此处 $U_s$ 把 $b$ 增大至 $e^{-s}b$，所以 $w(s)$ 与其一阶导数仍在该子空间内。一般正算子值测度 $A$ 的 $L^2$ 范数满足
$$
 \left(\int_I \langle A(ds)\rangle_{w(s)}\right)^{1/2}
      \le \langle A(I)\rangle_{w(s_0)}^{1/2}
              +\int_I\langle A(I)\rangle_{w'(r)}^{1/2}dr ,
                      \qquad I=[s_0,0] .                           \tag{5}
$$
以 $w(s)=w(s_0)+\int_I\mathbf1_{r<s}w'(r)dr$ 代入用三角不等式即可，此处密度连续可先作阶梯逼近。因此左端趋零。任意 $v\in\operatorname{Dom}K_n$ 时，同式给一致图上盖。

在 $A_{T'}$ 中代入 $w(s)$，还原为 $B_t v$，$L_s$ 变为 $e^{-s/2}L$。选择 $F'$ 在包含 $(C/c)\cdot[-B,B]$ 的区间为一，其中 $\operatorname{supp}G\subset[-B,B]$。因
$$
     e^{-s/2}L-T'=e^{-s/2}(L-t),\qquad dt=t\,ds/2,
$$
在 $G(L-t)$ 支撑内 $L/t$ 一致趋于一，式 (5) 的平方控制 (3) 的积分，常数只依固定倍率和 $G$。固定 $\epsilon$ 时以有限段恢复全部 $[cT,CT]$。

最后，在 $K_n$ 图中，$M<2b$ 支撑的输入可由上述留正余量的输入逼近。确实在适配标架的 $\log(2b/M)$ 坐标上推进是平移，整线一阶 Sobolev 输入若支在非负轴，则向正方向平移小量可得严格内支且在图中收敛。用未限 $\mathcal O$ 的一致图上盖，得 (3)。

[intercept]: ../../20261211-scale-rigidity/sphere/intercept.md
[velocity]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[combine]: ../../20261212-ising-12-scale-flow/combination.md
