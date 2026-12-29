# 中心盘的两枚正钉矩阵与迹范数

ising-03，Lacia。版本 1，2026-12-12 UTC。使用 02 [原格单盘单点 (1)–(4)](../../20261211-ising-c4-02-entropy/glide/site.md)、[原格图的两侧逼近](../../20261211-ising-c4-02-entropy/glide/disk.md#原格图的两侧逼近)及其候选前提。后一稿 Git blob 为 219530b60。沿用其重采样的增广菱形网。以下以原格两枚自旋的固定正钉代替二次微扰，不用矩阵小本征值的逆，也没有实时词、变号时间差分或多重时间极限。

## 原格矩阵

固定[题面 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)的三维最近邻单位耦合、精确临界零场、无限体积自由态。$R$ 取正整数，$I_R=\{z\in\mathbb Z^2:|z|<R\}$ 在零层。矩阵行列 $a,b$ 取遍盘内自旋图样。取 02 单点稿的同一换片权

$$
       W_{ab}=\mathbf1_{\{\sigma_{I_R}=a\}}
         \exp\big([J_0(b)-J_0(a)]/2+B_-(b)-B_-(a)\big).
$$

其中 $J_0$ 为零层内至少一端在盘内的键在 Gibbs 指数中的和，$B_-$ 为盘内站通向负一层的竖键指数和，括号记指定的盘内图样。取 $\sigma_\pm=\sigma_{\pm Re_0}$，$g_R^2=G(Re_0)$，$q_R=G(2Re_0)$。置

$$
 \begin{aligned}
      P_{ab}&=E[ W_{ab}(1+\sigma_+)(1+\sigma_-)],\\
      N_{ab}&=E[ W_{ab}(1+\sigma_+)(1-\sigma_-)],\qquad
                           Z_{ab}=\mathbf1_{\{a=-b\}},\\
      F_A&=\|P^{1/2} Z P^{1/2}\|_1,\qquad
      F_B=\|N\|_1 .
 \end{aligned}
$$

$\|\cdot\|_1$ 是奇异值之和。两张矩阵 $P,N$ 均逐项非负。$P$ 对称半正定，$NZ$ 也对称。精确有 $\operatorname{Tr}P=1+q_R$，$\operatorname{Tr}N=1-q_R$，因为取迹时换片权之和为一。记 $Y^\circ(X)$ 为 02 单点稿的单位盘读数。则

$$
 \boxed{\quad
       \limsup_{R\to\infty}\frac{F_B-F_A}{2q_R}
                  =\sup_X\frac{Y^\circ(X)}{G_X(2)} ,
       \qquad
       \text{完整 C}\ \Longleftrightarrow\
            \limsup_{R\to\infty}\frac{F_B-F_A}{2q_R}\le0 .
       \quad}                                                       \tag{1}
$$

正向和反向分别保留 02 单点稿各自的上游条件。**没有证明实际模型上 $F_B\le F_A+o(q_R)$。** 下文不要求 $P$ 或真空矩阵有满秩。

## 半空间正配分

记盘外全部零层记录为 $c$，其边际律为 $\rho(dc)$。将盘内用计数空间 $H_A$，盘外用 $H_B=L^2(\rho)$。在二者的实张量积中，将向量视作从 $H_B$ 到 $H_A$ 的 Hilbert–Schmidt 矩阵。记

$$
 \begin{aligned}
       \theta(a,c)&=\sqrt{\pi(a\mid c)},\qquad
       v(a,c)=E[\sigma_+\mid a,c],\qquad Y(a,c)=\theta(a,c)v(a,c),\\
       X_+&=\theta+Y,\qquad X_-=\theta-Y .
 \end{aligned}
$$

乘 $\theta$ 将零面函数等距搬到该张量积，真空向量为 $\theta$。由原格正负两侧条件独立和反射，

$$
       \|Y\|^2=q_R,\qquad
       \|X_\pm\|^2=1+q_R,\qquad
       X_-=Z X_+ Z_B ,
$$

$Z_B$ 是外记录的翻号酉。$X_+$ 的核非负。02 单点稿的换片公式将负侧单独改贴 $b$，所以

$$
                         P=X_+X_+^\top,\qquad
                         N=X_+ X_-^\top .                           \tag{2}
$$

确实给定 $a,c$ 后负侧指数权均值为 $\sqrt{\pi(b\mid c)/\pi(a\mid c)}$，同侧插入 $1\pm\sigma_-$ 使它再乘 $1\pm v(b,c)$，正侧只乘 $1+v(a,c)$。取条件和得 (2)。由此 $NZ=X_+ Z_B X_+^\top$ 对称。极分解或非零奇异值分解给

$$
       F_A=\|X_+^\top X_-\|_1,\qquad F_B=\|X_+ X_-^\top\|_1 .
$$

第一项用 $X_- = Z X_+Z_B$，再把 $X_+$ 的左右奇异向量分别消去。故有两个实距离

$$
 \begin{aligned}
 d_A^2&=\tfrac12(1+q_R-F_A)
         =\tfrac14 \inf_{O_B}\|X_+- X_- O_B^\top\|^2,\\
 d_B^2&=\tfrac12(1+q_R-F_B)
         =\tfrac14 \inf_{O_A}\|X_+- O_A X_-\|^2 .
 \end{aligned}                                                       \tag{3}
$$

下确界在相应实 Hilbert 空间的全部正交算子上取。只须将奇异值配对的有限正交系对齐后扩成正交算子，便得 (3)。特别 $0\le d_A^2,d_B^2\le q_R$，上盖取恒等即可。它们是两枚固定幅度的正钉净化向量对另一侧酉作用的最小距离，$F_B-F_A=2(d_A^2-d_B^2)$。

## 实对称与反对称的图

在实际切线的零面空间上，以普通复共轭 $C$ 的不动点为实空间。对被 $C$ 保持、真空循环且分离的 von Neumann 代数 $\mathcal A$，令

$$
 \begin{aligned}
      S(\mathcal A)&=\overline{\{L\Omega:C L C=L=L^*\}},\\
      K(\mathcal A)&=\overline{\{J\Omega:C J C=J=-J^*\}},
 \end{aligned}
$$

其中两行的算子均取自 $\mathcal A$。定义 $m(\mathcal A,v)=\|\operatorname{proj}_{S(\mathcal A)}v\|^2$，$v$ 为实向量。用实空间的正交补，

$$
 \begin{gathered}
             S(\mathcal A)^\perp=K(\mathcal A'),\qquad
             K(\mathcal A)^\perp=S(\mathcal A'),\\
    \langle v,(2R_{\mathcal A}-1)v\rangle
                            =m(\mathcal A,v)-m(\mathcal A',v).
 \end{gathered}                                                       \tag{4}
$$

确实自伴元作用真空的实闭包为 $S(\mathcal A)+iK(\mathcal A)$。它的虚内积正交补是交换子代数的对应空间，由标准 Tomita 对合与其伴随得到。分实部和虚部给两正交补关系。另对实 $v$，真空图投影的变分式可限于实算子，因为复共轭保持图。实算子分成对称 $L$ 和反对称 $J$ 后，双槽范数平方为 $2\|L\Omega\|^2+2\|J\Omega\|^2$。故 $2\langle v,R_{\mathcal A}v\rangle$ 是 $v$ 在 $S(\mathcal A),K(\mathcal A)$ 两个投影范数平方之和，给末式。

## 固定幅度下的两个估计

在原格取 $w_R=Y/g_R$，沿给出切线 $X$ 的任一列强收敛到 $v=\psi_1^X$，这是 02 圆盘稿的单点传递。令 $L$ 为作用于 $H_A$ 的任一有界实对称算子。则

$$
       \frac{d_A^2}{g_R^2}
           \ge\frac{|\langle w_R,L\theta\rangle|^2}
                   {\|L\theta\|^2+g_R^2\|L w_R\|^2} .
                                                                    \tag{5}
$$

若分母为零，右边取零。确实 $L$ 在两枚向量 $X_+,X_-O_B^\top$ 上的二次型之差为 $4g_R\langle w_R,L\theta\rangle$。用差向量乘 $L$ 作用于和向量来配对。后者范数平方至多为 $2\|L X_+\|^2+2\|L X_-\|^2$，再取 (3) 的下确界即得。另一方面，对任一一致有界的实反对称 $J$ 作用于 $H_A$，在 (3) 第二行取 $O_A=e^{2g_R J}$，得

$$
       \frac{d_B^2}{g_R^2}
                 \le\|w_R-J\theta\|^2+O_{\|J\|}(g_R).               \tag{6}
$$

这里 $\|w_R\|^2=q_R/g_R^2$ 有共同正上下界，而 $g_R\to0$。交换 $A,B$ 后两式也成立，此时算子在矩阵的右侧按转置作用。估计 (5)–(6) 只对固定的有界测试取极限，不对随 $R$ 放大的最优矩阵求 Taylor 余项。

## 两侧传递

记 $\mathcal M_r$ 为连续增广网在零时中心、半径 $r$ 的开菱形代数，$\mathcal N_1$ 为 02 圆盘稿的单位盘外开片代数。按其[原格图的两侧逼近](../../20261211-ising-c4-02-entropy/glide/disk.md#原格图的两侧逼近)，$\mathcal M_1$ 的内部生成词可由原格内片矩阵强星逼近，$\mathcal N_1$ 的外部生成词可由外片矩阵作同样逼近，且

$$
               \mathcal M_{1+\epsilon}'\subset\mathcal N_1
                                              \qquad(\epsilon>0).
$$

这里仅需固定的乘法与局部重采样词。其格上范数有共同上盖，闭包中任意给定的真空图向量可先用有限词逼近。按实部及对称、反对称平均可以分别使用 (5) 和 (6)，因为各片迹乘法与重采样的实结构在极限中保持。盘内外的这些生成元都在相应的单侧全算子代数中，外部可先取严格外部的有限窗。此处用到了交换子包含，不要求单位盘上的 Haag 对偶。

令 $Y_r(X)=\langle v,(2R_{\mathcal M_r}-1)v\rangle$。对内片用 (5) 的所有对称词和 (6) 的所有反对称词，按 (4) 得

$$
 \begin{aligned}
   \liminf\frac{d_A^2}{g_R^2}&\ge m(\mathcal M_1,v),\\
   \limsup\frac{d_B^2}{g_R^2}&\le m(\mathcal M_1',v).
 \end{aligned}
$$

对外片作相反的估计，用上述包含得

$$
 \begin{aligned}
   \liminf\frac{d_B^2}{g_R^2}&\ge m(\mathcal M_{1+\epsilon}',v),\\
   \limsup\frac{d_A^2}{g_R^2}&\le m(\mathcal M_{1+\epsilon},v).
 \end{aligned}
$$

所以沿给定切线列，$(F_B-F_A)/(2g_R^2)$ 的下极限至少为 $Y_1(X)$，上极限至多为 $Y_{1+\epsilon}(X)$。除以 $q_R/g_R^2\to G_X(2)$。与 02 单点稿 (2) 相同，把 $1+\epsilon$ 的盘换成另一枚实际切线的单位盘时，随同换元的单位热时变为 $1/(1+\epsilon)$，对归一化点波的误差为一致的 $O(\epsilon)$。这是因为点波在正紧时间段上一阶能量矩有共同上盖，且范数有共同正下盖。取遍实际切线再送 $\epsilon\downarrow0$，证 (1)。

## 还差的符号

两份迹范数既可由 (2) 的实矩阵读，也可用 (3) 的两份实正交逼近。要证中心盘的真实上界，需要使盘外记录上的最优配准残差至多等于盘内的最优残差加 $o(q_R)$。仅由 $F_A,F_B\le 1+q_R$ 和各自的非负性没有给出该方向。
