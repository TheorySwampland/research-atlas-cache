# 实部与虚部都可变时的相位接触

`ising-c4-01` · 候选。这是[有限图极值](tube.md)的连续版本。这里比较两条任意实际磁切线，不要求事先有尺度律、共同二点或同一场单位。与 t13s 的[实轴高阶接触][touch]不同，所比较的是同一复源在两条切线上的配分辐角，允许虚部和整体角度按同一任意正数放大。通过二阶和四阶两次局部取迹，排除任何非一的比例。

## 定理

记 $Z$ 为两枚实际磁切线 $X,Y$ 之一，均允许乘固定正常数。写
$$
       M_Z(z)=E e^{Z(z)},\quad L_Z(z)=\log M_Z(z),\quad
       U_Z(h,v)=\Im L_Z(h+i v).
$$
$h,v$ 为非零非负紧支实光滑窗。设 $c v\le h\le C v$，$0<c\le C<\infty$，$O=\{v>0\}$。设 $\lambda>0$，$v$ 在 $Y$ 的首根前，$\lambda v$ 在 $X$ 的首根前，即两枚虚窗从零到所定强度配分都严格正。由[有号管推论](consequence.md)可在所用点附近取对数。若
$$
 \boxed{\quad D(h,v)= U_X(h,\lambda v)-\lambda U_Y(h,v) \quad}       \tag{1}
$$
对 $h,v$ 在 $O$ 内的任意有限维实光滑紧支扰动取局部最大，或取局部最小，则
$$
                     \lambda=1,\qquad X\overset{\rm law}=Y .        \tag{2}
$$
每个有限维空间的邻域可单独选。局部对数的选择不影响极值。更局部地，若在任一开球内允许两类扰动，且 $Y$ 在该球内的复磁化实部、虚部均几乎处处严格正，仍得到 $\lambda=1$。此时直接得到的是两份复倾斜后在该球上的全部读数相同。

输入除[有限图管定理](tube.md)外，使用 t13s `53550e6` 的[中心化短点平方][square]、[全尺度界][basis]及 t13t `5f3ffff` 的[分离磁矩实解析][kernel]。后者只用于从 $O$ 延到全域。它们仍按候选工作稿使用。以下写局部最大，最小时所有符号同时反转。

## 复倾斜与严格正性

在各自的 $z_X=h+i\lambda v,\ z_Y=h+i v$ 上写 $m_Z=D L_Z(z_Z)$、$C_Z=D^2 L_Z(z_Z)$。各阶导数在有界窗上有局部平方可积核，$m_Z$ 局部有界。确实将指数级数逐项按绝对源用零场 Wick 上盖，未与源配对的自由点形成互不重叠的二点配对，余下的自由点用有界二点行和。源间配对可和，取对数的有限阶导数只乘不重复插槽。二点核在紧集上由 $C(1+|x-y|^{-p})$ 盖住，$p<3/2$。下文所有半径固定的乘积还可先按多线性型读取。

写 $m_Y=r+i p_1$。有 $r,p_1>0$ 几乎处处于 $O$。证明对任意非负紧支测试 $q$ 考虑标量
$$
          m(a,b)[q]=D L_Y(a+i b)[q].
$$
当 $b$ 在首根前且非负、$a$ 实时，$\Im m(a,b)[q]\ge0$，由[管定理 (2)](tube.md)及矩传递。零实部时还不小于 $E Y(q)Y(b)$，因为沿正虚射线的虚磁化 Taylor 系数非负，参见[逐阶非负][delete]，或由有限图的一维 Pick 展开与首根前逐站导数得到。取 $a=\zeta h$，$b=v$，即考虑 $D L_Y(\zeta h+i v)$。一条固定宽度的复带 $|\Im\zeta|<\epsilon$ 内实际虚部非负且在首根前，由 $h\le C v$。沿 $0\le\Re\zeta\le1$ 作正调和函数 Harnack 比较，给
$$
                  \int q\,p_1\ge c_{h,v} E Y(q)Y(v).
$$
常数不依赖 $q$。二点在互异点严格正，故 $p_1>0$ 几乎处处。

对实部，正实场下复磁化的实部非负，由多变量 Lee–Yang，亦见 [09 端的有限图输入][nine]。具体当实部逐站严格正时，固定其余场，单站两个系数的模之比至多一，故该站磁化实部非负。非严格情形在配分非零处取极限。考虑 $D L_Y(h+i\zeta v)$，$\zeta$ 在 $[0,1]$ 的固定复邻域内，实部仍非负且虚部模在首根前，由 $h\ge c v$ 及管定理。对实部作同样比较。$D L_Y(h)[q]\ge c_h E Y(q)Y(h)$，因为分子按正场的非负矩展开，保留一次项。由此得 $r>0$ 几乎处处。

## 两次取迹

取实非负紧支光滑 $a$，支撑紧含于 $O$。设 $\phi_{\epsilon,x}$ 是标准非负光滑单位质量磨光核。$\operatorname{tr}_{a,\epsilon}$ 表将两个 $h$ 插槽设为 $\phi_{\epsilon,x}$ 后对 $a(x)\,dx$ 积分。两次取迹使用独立的 $x,y$，尺度均为 $\epsilon$。记 $m=m_Z,C=C_Z$。有
$$
 \begin{aligned}
   \lim_{\epsilon\downarrow0}\Im\operatorname{tr}_{a,\epsilon} C
        &=-\Im\int a\,m^2,\\
   \lim_{\epsilon\downarrow0}\operatorname{tr}_{a,\epsilon}D^3 L_Z[k]
        &=-2\int a(x)m(x) C[k](x)\,dx,\\
   \lim_{\epsilon\downarrow0}\operatorname{tr}_{a,\epsilon}^2 D^4 L_Z
        &=\iint a(x)a(y)
             \{4m(x)m(y)C(x,y)-2C(x,y)^2\}\,dxdy .
 \end{aligned}                                                       \tag{3}
$$
$k$ 为固定实光滑源，或有界紧支源。最后一行用复数的普通平方。**第一行只对虚部取极限**，不相减两条切线的发散常数。

为证 (3)，在复倾斜下写 $A=Z(\phi_{\epsilon,x}), B=Z(\phi_{\epsilon,y})$，记 $m_A,m_B$ 为倾斜均值，$C(A,B)$ 是倾斜协方差。零场中心化的 $\int a A^2$ 在每个固定有限阶范数趋零，故在乘指数权或固定磁读数后也可用。第一、二行按协方差和三阶累积量展开即得。第四阶累积量为
$$
 \begin{aligned}
 &\operatorname{Cov}(A^2,B^2)
       -2m_A\operatorname{Cov}(A,B^2)
       -2m_B\operatorname{Cov}(A^2,B)\\
 &\hspace{18mm}+4m_A m_B C(A,B)-2 C(A,B)^2 .
 \end{aligned}
$$
积分后前面三项趋零。可以先从每枚平方精确扣掉它自己的零场均值，$\int a m_A A$ 的各固定阶矩有统一上盖。后两项用核的局部平方可积性及磨光收敛。整个过程不需要给定分布场有逐点平方。

## 二阶接触

$D_b$ 以下表示实源 $h$ 方向的导数，$D_v$ 表虚窗方向，连写表示 (1) 的混合导数。先有 $D_b=D_v=0$，故在 $O$ 内
$$
                  m_X=r+i\lambda p_1,\qquad m_Y=r+i p_1 .
$$
$D_{bb}$ 非正，按 (3) 第一行有 $\operatorname{tr}_{a,\epsilon}D_{bb}\to0$。所以 $D_{bb}=0$。例如对 $a=\chi^2$，由非正半定型的 Cauchy–Schwarz 控制任意两磨光点的交叉项，积分后得 $\chi^{\otimes 2}D_{bb}=0$。全 Hessian 非正即给 $D_{bv}=0$。于是存在实核 $R,I$ 使
$$
      C_Y=R+i I,\quad C_X=R+i\lambda I,\quad
                   D_{vv}=\lambda(1-\lambda^2) I=:T                \tag{4}
$$
于 $O^2$。纯实源三阶导数 $D_{bbb}$ 也为零，因为所有低阶纯实源导数为零且在两侧取极大。

## 四阶接触

记 $P=D_{bbbb}$、$B=D_{bbv}$。对任意实内扰动 $q,k$ 取
$(h,v)\mapsto(h+tq,v+t^2 k)$，在四阶比较得
$$
       \frac1{24}P[q^4]+\frac12 B[q,q,k]+\frac12 T[k,k]\le0 .       \tag{5}
$$
这里的 $k$ 也可用任意紧含在 $O$ 内的有界可测实源，由固定 $q$ 后核的平方可积性延拓。按 (3) 后两行和 (4)，
$$
 \begin{aligned}
       \lim\operatorname{tr}_{a,\epsilon} B[k]&=-2T[a p_1,k],\\
       \lim\operatorname{tr}_{a,\epsilon}^2 P&=4T[a p_1,a p_1].
 \end{aligned}                                                       \tag{6}
$$
第一式取 $\lambda$ 倍的两个三阶复导数之差的实部，故用 $m_X C_X-m_Y C_Y$ 的实部。第二式中 $C_X^2$ 与 $\lambda C_Y^2$ 的虚部抵消，$m m C$ 只有三份虚部相乘的差保留。

取 $a=\chi^2$，$W$ 为实白噪声，
$$
            q_\epsilon=\int\chi(x)\phi_{\epsilon,x}\,W(dx),
            \qquad k=a p_1 .
$$
$q_\epsilon$ 几乎处处光滑，支撑紧含于 $O$，因此 (5) 对它成立。不要求以正概率有限幅度改变背景。对 (5) 左边取白噪声均值，三项极限依次为
$$
       \tfrac12 T[k,k],\qquad -T[k,k],\qquad\tfrac12 T[k,k].
$$
故左边按一次范数趋零。它是次数至多四的非正高斯多项式，按超收缩与插值（同[实轴接触稿 (5)][touch]），二次范数也趋零。取第四混沌，得到 $\chi^{\otimes4}P=0$。这里第四混沌核恰为 $P$ 的各槽磨光后乘 $\chi^{\otimes4}/24$，在二次范数中收敛。改变 $\chi$ 得整个 $P=0$。

回到 (6) 第二式得到 $T[a p_1,a p_1]=0$。由 $T$ 半定及 $a$ 可为任意光滑平方，$T$ 消去所有 $a p_1$。$p_1$ 几乎处处正，故这些向量的线性张成在 $L^2(O)$ 中稠密，即 $T=0$。然而 (3) 第一行给 $\lim\Im\operatorname{tr}_{a,\epsilon} C_Y=-2\int a\,r p_1<0$ 对每个非零 $a$，所以 $I\ne0$。由 (4) 只能 $\lambda=1$。

## 同律与剩余问题

此时 (1) 在两组复源的共同小邻域是一个全纯函数的虚部，每个有限维方向均由调和极值原理成为常数。因而两份复倾斜后的指数矩在 $O$ 内任意紧支实窗上相同，先局部再按整函数等式作任意复延拓。以 $O$ 内光滑紧支截断逼近 $-h-i v$，用 Wick 界和支配收敛去掉倾斜。于是 $O$ 内场律相同。由分离磁矩实解析，从内球延拓到全部互异构形，Wick 上盖排除对角余项，全部混合矩相同，再由指数矩得同律。

若 $\lambda$ 被取为全局比较中的最优常数，(2) 排除了在上述条件下的实际内点接触。**尚未排除**比较常数只能沿实源趋零、硬边界、纯虚首根、支撑逃逸或跨尺度稀疏阵列逼近。这一结论本身未选出 Comparator C。

[touch]: ../../20261211-tangent-uniqueness/field/touch.md
[square]: ../../20261211-tangent-uniqueness/rigidity/square.md
[basis]: ../../20261211-tangent-uniqueness/REFERENCE.md
[kernel]: ../../20261211-conformal-locality/stress/kernel.md
[nine]: ../../20261211-ising-c4-09/tube.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
