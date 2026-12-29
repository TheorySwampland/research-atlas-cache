# 只在零时刻拿首态彼此检验转动

ising-10，Lacia。采用 t16v [首态转动 (1)–(4)](../../20261211-tangent-uniqueness/shell/ground/boost.md)、[全律选择](../../20261211-tangent-uniqueness/shell/ground/selection.md)、07 [首态水平解析与两半径](../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)、[磁归一 (1)](../../20261211-ising-c4-07-radial-comparison/exterior/record.md)及其候选前提。这里把转动检验的另一端限制为**零物理时间的平移首态**。不预先假设这些态在物理时间半群下张成不变子空间。最后一步用预解式的变分取等证明所需的不变性。

## 判据

固定一条实际归一磁切线 $X$，取轴距一二点 $K(1)=1$。$\xi$ 为真面磁迹，$D$ 为物理梯度，$A=D^*D$ 为物理时间非负生成元，$P_t=e^{-tA}$，$\tau_x$ 沿面移动读数支撑，$\partial_i$ 为相应反对称生成元。记 $J_i=L_{y_i}$ 为刚体推进，$L_f=D^* f D$ 只在相应型域上使用。对 $r>0$，
$$
        B_r=r^{-1}L_{r^2+|y|^2},\qquad B_r v_r=\lambda_r v_r,\qquad
        h(r)=r\lambda_r,\qquad v_{r,x}=\tau_x v_r .
$$
$B_r$ 取整个有限能域。$v_r$ 是去常数后单位首态，按递增方向定号。$1<c\le \lambda_r\le C$，$v_r$ 径向，随 $r$ 强连续。只用如下等式，
$$
    \boxed{\qquad
      \langle J_1 v_r,v_{s,x e_1}\rangle
           =r\langle\partial_1 v_r,v_{s,x e_1}\rangle
               \qquad (r,s>0,\ x\in\mathbb R).
       \qquad}                                                      \tag{1}
$$
所有配对均在真面二次空间。左边也就是以 $D v_r D v_{s,x e_1}$ 乘标记测度后第一位置坐标的积分。每对有序半径只须检验在有限处有聚点的任一组 $x$，由水平解析即可。若遍历实际切线，第一半径只须用一，由共同换元得其余。此处未证明 (1)。

在上列前提下，(1) 蕴涵该条切线有尺度律。更确切地，有 $2\alpha\le d\le 2\beta$ 使所有 $r>0$ 满足
$$
  K(u)=u^{-d},\qquad \lambda_r=d,\qquad
         (2r)^{-d/2}v_{r,x}=u_r^x ,
                                                                    \tag{2}
$$
其中 $u_r^x$ 为正高度磁点的面预测。于是对每条实际切线检验 (1)，可由[正高度点 (3)–(4)](../../20261211-scale-rigidity/lacunary/pole.md)、[首态选择末节](../../20261211-tangent-uniqueness/shell/ground/selection.md#回到全律与反向)及所引 07 排慢漂移与换单位论证推出完整 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md)。逆向由同稿的尺度律共形提升及刚体转动得到。共同模型、全正实格距及混合矩口径见[入口](../ATTEMPT.md)。不要求原格有纯幂单位。

## 零时刻的两个核

记
$$
         F_{rs}(x)=\langle v_r,v_{s,x}\rangle,\qquad
         U_{rs}(x)=\langle A^{1/2}v_r,A^{1/2}v_{s,x}\rangle
                         \qquad(x\in\mathbb R^2).
$$
均为径向。由 $\tau_x^{-1}J_i\tau_x=J_i+x_i A$ 的型等式，把 (1) 用于两端，得到
$$
 (r+s)\nabla F_{rs}=-x U_{rs},\qquad
 (h(r)-h(s))F_{rs}
     =(r^2-s^2-|x|^2)U_{rs}-2r x\cdot\nabla F_{rs}.                 \tag{3}
$$
第二式直接将两个本征方程互测后相减，交叉项的号来自 $\langle\partial_i v_r,v_{s,x}\rangle=-\partial_{x_i}F_{rs}$。两个方程的右端都没有正物理时间平移。

$r\ne s$ 时消去 $U_{rs}$，解一阶方程得
$$
 \begin{split}
        d_{rs}&=(h(r)-h(s))/(r-s),\\
        F_{rs}(x)&=k_{rs}\left(1+\frac{|x|^2}{(r+s)^2}\right)^{-d_{rs}/2},
                    \qquad k_{rs}=\langle v_r,v_s\rangle ,\\
        U_{rs}(x)&=\frac{d_{rs}(r+s)}{(r+s)^2+|x|^2}\,F_{rs}(x).
 \end{split}                                                        \tag{4}
$$
零初值也包括在内。$d_{rs}$ 严格正。事实上 $h$ 是 $r^2$ 的递增凹函数，试用两端本征向量时，割线斜率夹在两份严格正的 $\|Dv\|^2$ 之间。$r\mapsto v_r$ 在正半径的紧段上也按共同型范数连续，因各型相对连续，本征向量强连续，且其型值收敛。故令 $s\to r$ 时，$d_{rs}\to h'(r)=2r\|Dv_r\|^2$，(4) 也对 $r=s$ 成立。

## 远处水平平均消去系数

取光滑紧支非负面概率窗 $\psi$，在原点附近严格正，$\psi_L(x)=L^{-2}\psi(x/L)$。写 $v_r(f)=\int f(x)v_{r,x}\,d^2x$。对固定 $r,s$ 有
$$
     \frac{\langle v_r(\psi_L),v_s(\psi_L)\rangle}
          {\|v_r(\psi_L)\|\,\|v_s(\psi_L)\|}\longrightarrow1 .
                                                                    \tag{5}
$$
将 $L$ 取作长度单位，两者是同一条 $X_{[L]}$ 上的首态，半径为 $r/L,s/L$。由 07 的磁归一 (1)，两者按各自正常数再除后均二次接近这条切线上的 $\xi(\psi)$，其二次范数有共同正下盖。(5) 不需要 (1)。

由[水平不集中 (1)](../../20261211-tangent-uniqueness/harnack/rotation/window.md)，在固定 $r$ 下
$\int_{|x|\le L}F_{rr}(x)\,d^2x\ge c_r L^{2-2\beta}$，$L$ 充分大。与 (4) 比较得 $d_{rr}\le2\beta<2$。因此 $\|v_r(\psi_L)\|^2$ 渐近于
$$
         (2r)^{d_{rr}} L^{-d_{rr}}
                     \iint\psi(x)\psi(y)|x-y|^{-d_{rr}}\,d^2x\,d^2y .
$$
(5) 首先迫使 $k_{rs}>0$。若 $d_{rs}\ge2$，混合项为 $O_{r,s}(L^{-2}\log L)$，与 (5) 矛盾。故对混合项也可按同一公式取渐近，首因子换成 $k_{rs}(r+s)^{d_{rs}} L^{-d_{rs}}$。比较幂次得
$$
                \frac{h(r)-h(s)}{r-s}
                    =\frac{h'(r)+h'(s)}2 .                         \tag{6}
$$
将任一段二等分再用 (6)，得 $h'$ 的中点等式。由连续性 $h'$ 仿射，由 $\lambda_r$ 在整个正半轴有界，$h(r)=dr$。再比较 (5) 的系数得 $k_{rs}=(2\sqrt{rs}/(r+s))^d$。

## 从静态核到分布值的入口

记 $w_r^x=(2r)^{-d/2}v_{r,x}$，用同样的圆括号表示沿面取窗。于是 (4) 变为
$$
 \begin{aligned}
   \langle w_r^0,w_s^x\rangle
       &=((r+s)^2+|x|^2)^{-d/2}=C_{r+s}(x),\\
   \langle A^{1/2}w_r^0,A^{1/2}w_s^x\rangle
       &=-\partial_r C_{r+s}(x).
 \end{aligned}                                                      \tag{7}
$$
由于 $d<2$，任意实光滑紧支面窗 $f$ 的 $w_r(f)$ 在 $r\downarrow0$ 时二次 Cauchy，极限记作 $w_0(f)$。用 07 磁归一 (1) 于原切线，得到 $w_0(f)=c_X\xi(f)$。因上述 $\psi$ 的两个极限范数均严格正，这一常数对所有 $f$ 相同且严格正。两点核比较得 $c_X^2 K(|x|)=|x|^{-d}$，由 $K(1)=1$ 得 $c_X=1$。滑动幂给 $d\in[2\alpha,2\beta]$。欧氏性与面预测给出
$$
           \langle\xi(f),P_t\xi(g)\rangle
                   =\iint f(z)g(y)C_t(y-z)\,d^2z\,d^2y .
                                                                    \tag{8}
$$
单凭 (8) 不能宣称首态已经是正高度磁点。

## 预解式取等

固定 $f$，置 $a=\xi(f)$，$z(t)=w_t(f)$。对任意 $q>0$，在物理型域定义
$$
                  b=\int_0^\infty e^{-qt}z(t)\,dt .
$$
这个积分在型范数中绝对收敛。事实上 $z(t)$ 的范数有界，(7)–(8) 给出 $\|A^{1/2}z(t)\|^2=\|A^{1/2}P_t a\|^2\le C\|a\|^2/t$。在各紧正时间段，(7) 给型范数连续性。仍用 (7)–(8)，令 $R=(q+A)^{-1}$，有
$$
         \langle a,b\rangle=\langle a,R a\rangle,\qquad
         q\|b\|^2+\|A^{1/2}b\|^2
              =q\|R a\|^2+\|A^{1/2}R a\|^2=\langle a,R a\rangle .
$$
在 $q+A$ 型范数内展开 $b-R a$ 的平方，得到零。因此 $b=R a$。对所有 $q>0$ 用拉普拉斯变换唯一性和二次连续性，得到 $w_t(f)=P_t\xi(f)$ 于每个正时刻。按面平移连续性使 $f$ 趋向点，即得 (2)。

此步只用两个核的零时刻恒等式。没有将由首态生成的静态子空间先验视为物理时间不变，也没有假设 $A$ 的某个压缩已自伴。
