# 联合闭型中位置余量的旋度

**第二批，候选条件证明。** 除本目录第一批输入外，采用本端[联合入域 (1)](../evolution/domain.md)及其所引 t16x [分离跳跃 (1)–(2)](../../20261211-ising-kac-fold/mirror/jump.md)，再用 07 [闭型分解 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/shell/form.md)、[标记传递 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)、[全平面尾 (1)](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)、t16x [二次位置损失 (1)–(9)](../../20261211-ising-kac-fold/generator/loss.md)。先在固定实际切线内工作。以下的旋度是 07 联合闭型的反对称微分，变量是同一张面上的两个标记位置。磁窗的 (1) 与 t16x [二阶位移 (1)](../../20261211-ising-kac-fold/mirror/motion.md)同期重合。入域亦参见该端[位置能量证明 (1)](../../20261211-ising-kac-fold/mirror/domain.md)。

## 两个空间

真面磁迹 $\xi$ 的律为 $\pi$，$\mathcal H=L^2(\pi)$。写 $u_F=E[F\mid\xi]$，$F$ 为有界正高度紧支读数。面上物理时间传递为 $P_s=e^{-sA}$。取固定正高度磁参考 $H$，按 07 稿设
$$
 \mathcal E=L^2(\pi(d\xi) M_\xi(dy)),\qquad
 \mathcal B=L^2(\pi(d\xi) M_\xi(dy)M_\xi(dz)).
$$
$D:\mathcal H\to\mathcal E$ 为闭物理梯度，$D^*D=A$，$Du_F=b_F$。令 $P$ 为 $\mathcal E$ 中投到 $\overline{\operatorname{Ran}D}$ 的正交投影。用 $S_s=e^{-sK}$ 表联合标记传递，形式域 $\mathscr V$，$d:\mathscr V\to\mathcal B$ 为反对称微分。以 $Y_i$ 表乘第 $i$ 个水平坐标。定义
$$
             R_i u_F=(1-P)Y_i b_F,\qquad
             R=(R_1,R_2).
$$
$P$ 与时间传递 $P_s$ 的作用空间不同。这里 $\mathcal E$ 上的测度有限，另文的全轨道测度 $\mu$ 不参与固定切线的算子计算。

## 非梯度部分的精确能量

对上述 $F$ 有 $Y_i b_F,R_i u_F\in\mathscr V$，且
$$
 \boxed{\quad
    D^*R_i u_F=0,\qquad
    d R_i u_F(y,z)=(y_i-z_i)c_F(y,z),\qquad
    \sum_i\|K^{1/2}R_i u_F\|_{\mathcal E}^2
          =\tfrac12 E\iint |y-z|^2 |c_F(y,z)|^2 M(dy)M(dz).
 \quad}\tag{1}
$$
其中 $c_F$ 是[两点核 (1)](../energy/kernel.md)的条件三点系数。

确实，由入域、交织和分解，
$$
      S_sD=DP_s,\qquad
      \|K^{1/2}w\|^2=\|D^*w\|^2+\tfrac12\|dw\|^2
                       \quad(w\in\mathscr V).
$$
$P$ 约化 $K$。在 $P\mathscr V$ 上 $d=0$，因为 $D A^{-1/2}$ 在去常数空间到 $P\mathcal E$ 的酉识别下把 $A$ 搬为 $K$ 的限制，且 $D^*(D A^{-1/2})=A^{1/2}$ 在相应域上成立。对光滑紧支实 $a$，
$$
         D^*(a b_F)=L_a u_F,\qquad
         d(a b_F)(y,z)=(a(y)-a(z))c_F(y,z) .
 \tag{2}
$$
前者由[法向链式法则](../energy/chain.md)配型核，后者由[入域 (1)](../evolution/domain.md)代入 07 的 $d$ 展开。乘 $a$ 的入域可用有界型逼近。取 $b_F$ 的测试代数逼近，先光滑截断到共同的函数值界，链式法则和子列支配收敛给同型收敛。乘 $a$ 新增的跳项只需 $E\iint k(y,z)|a(y)-a(z)|^2 M(dy)M(dz)<\infty$，由全平面尾满足。

取 $a(y)=y_i\chi(y/L)$，$L\to\infty$。位置项在 $\mathcal E$ 中收敛，由[平方标定 (8)](../energy/square.md)的六次逆距远尾。第一式右端收敛到 $B_i u_F=L_{y_i}u_F$，见[仿射通量 (1)–(8)](../../20261211-conformal-locality/choice/comparison/flux.md)。第二式右端有平方可积包络 $C|y-z|\,|c_F(y,z)|$。具体地按 07 全平面尾，$R=1+\max(|y|,|z|)$，$r=|y-z|$，在 $R$ 的大二幂档中，$r\le cR$ 的积分至多 $C R^2 R^{-6}\int_0^{cR}dr=C R^{-3}$，其余至多 $C R^2 R^2R^{-6}\int(1+|z|)^{-3}d^2z=C R^{-2}$，可交换两端。紧片同样可积。故按闭型分解，截断在型范数中 Cauchy。去掉梯度部分不改旋度，即得 (1)。

## 无零模与跨高度表示

$K$ 的核为零。若 $S_s w=w$ 对所有 $s>0$，则保正性和二次压缩给 $S_s|w|\ge |w|$ 且范数不增，故也取等。另一方面 $1=b_H=D u_H$，
$$
       \langle |w|,1\rangle
          =\langle |w|,S_s 1\rangle
          =\langle |w|,D P_s u_H\rangle\longrightarrow0 .
$$
末步用 $\|D P_s\|\le C s^{-1/2}$。因此 $w=0$。不需 $S_s$ 保一。

在 $\ker D^*$ 上有等距映射
$$
             w\longmapsto(s\mapsto d S_s w)
                \quad\text{到 }L^2((0,\infty),ds;\mathcal B).
 \tag{3}
$$
这是因为 $\|dS_s w\|^2=2\|K^{1/2} S_s w\|^2=-\partial_s\|S_s w\|^2$，且无零模。特别对任意上述 $F,G$，
$$
 \boxed{\quad
   \sum_i\langle R_i u_G,R_i u_F\rangle
      =\int_0^\infty\sum_i
          \langle d S_s R_i u_G,d S_s R_i u_F\rangle_{\mathcal B}\,ds .
 \quad}\tag{4}
$$
积分绝对收敛。其 $s\downarrow0$ 的被积式由 (1) 极化给出，因 $R_i u_F\in\mathscr V$。这里不要求 $d S_sR_i u_F$ 是 $dR_i P_su_F$。

## 与上一批余量的关系

取 $f$ 为光滑紧支实面窗，$u_t(f)=P_t\xi(f)$。在 (4) 右侧令 $u_F=u_t(f)$。按位置损失稿，$W=L_{|y|^2}-\sum_i B_i A^{-1} B_i$ 在该磁向量上存在，且
$$
         W u_t(f)/(2t)\ \longrightarrow\
            V(f)-V_0(f),\qquad
         V_0(f)=(1-|\mathbf P|^2/(2A^2))\xi(f) .
$$
$\mathbf P$ 是物理水平动量。对任意上述 $G$，有
$$
        \langle u_G,Wu_t(f)\rangle
                    =\sum_i\langle R_i u_G,R_i u_t(f)\rangle .
 \tag{5}
$$
这把位置损失稿 (3) 的第一枚磁窗换成普通正高度读数。确实二次权截断配对先给 $\sum_i\langle Y_i b_G,Y_i Du_t\rangle$，因两端都在位置乘子域，可去截断。再用位置损失稿 (2) 的 $P Y_i Du_t=D A^{-1} B_i u_t$ 与 $D^*Y_i b_G=B_i u_G$。$A^{-1} B_i u_t$ 在该稿的 $B_i$ 闭包域内，故可用对称性，或直接用其正高度积分逼近，给 (5)。

从而有
$$
 \boxed{\quad
  \langle u_G,V(f)-V_0(f)\rangle
   =\lim_{t\downarrow0}\frac1{2t}\int_0^\infty\sum_i
         \langle d S_s R_i u_G,d S_s R_i u_t(f)\rangle_{\mathcal B}\,ds .
 \quad}\tag{6}
$$
这对每个正高度预测成立，左侧向量由它们唯一决定。若以 $\Pi$ 记 $\mathcal H$ 到真面磁线性窗的正交投影，则 $V(f)-V_0(f)$ 已与全部这些线性窗正交，见位置损失稿 (5)。因此[平均谱稿](white.md)的 $N(f)$ 在此可写为
$$
                  N(f)=(1-\Pi)V_0(f)+V(f)-V_0(f).
$$
排除 $\lambda>0$ 的充分条件为 (6) 的右边在足够多窗上严格等于 $-\langle u_G,(1-\Pi)V_0(f)\rangle$。按 t16x [非线性谱判据](../../20261211-ising-kac-fold/generator/spectrum.md)，每个 $X$ 只需有一枚非零实 $f$ 对稠密的 $u_G$ 成立。

## 不能直接取二次入口

对每枚非零 $f$，由 (3) 及位置损失稿 (4) 的严格主项，
$$
   \int_0^\infty\sum_i
          \left\|\frac{d S_s R_i u_t(f)}{2t}\right\|^2_{\mathcal B}\,ds
     =\frac{\langle u_t(f),Wu_t(f)\rangle}{4t^2}
          \asymp_f t\,g(t)^2\longrightarrow\infty .
 \tag{7}
$$
$g(t)\gtrsim t^{-\alpha}$、$\alpha>1/2$。因此 (6) 的第二枚向量并不在这里的联合二次空间有弱极限。即使在有尺度律的切线上亦然。上式没有排除局部能带内的极限，也没有给出 (6) 中不同高度的配对符号。
