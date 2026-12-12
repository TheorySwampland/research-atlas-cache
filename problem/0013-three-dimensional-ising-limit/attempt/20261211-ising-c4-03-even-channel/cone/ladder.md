# 最低振子的一枚跃迁和单条定标

ising-max-03，Lacia。接[最低波的分布 (1)–(7)](law.md)，另取 02 [有界带 Liouville (3)–(4)][unique] 及[振子单波 (1)–(4)][eigen]（Git blob `43c43c829aaa`），保留所有候选前件。$K$ 是题定模型的任一非空双向紧不变集，$\delta$ 是该集的最小磁指数减去 $1/2$。沿用 $Q=\Lambda^2,\ H=M^2,\ T_x=(H/x+xQ)/2,\ T=T_1$，下标 $X$ 与正实 $x$ 区分同前。此处只需比较 $K$ 上的**全体翻号奇**谱底。$\Phi_X$ 是磁点，$Z_X$ 是奇内部低质量相容代表。

## 一个角度的判据

总有 $0<\lambda\le\delta$ 且取到。严格小于时用前页的证明；若最小磁权支撑全部以该指数固定，就在一枚固定切线上以 02 的 $e^{-Q/2}Z_X$ 试探，给出 $\lambda\le\delta$。低于 $1/2$ 的紧性仍给取到。固定一枚取到的 $X$ 与归一最低波 $u$。则以下六项等价。

1. $\operatorname{Var}_u Q=\lambda$。
2. $(Q-\lambda)u$ 是 $T$ 在 $\lambda+2$ 处的本征波。
3. $u_x=e^{(1-x)Q/2}u$ 在某个 $x>0,\ x\ne1$ 满足 $T_xu_x=\lambda u_x$。
4. $x^\lambda\langle u,e^{(1-x)Q}u\rangle=1$ 在某个 $x>0,\ x\ne1$ 成立。
5. $e^{Q/2}u$ 在有限长度带上为同一非零常数乘 $Z_X$，$\lambda=\delta$，**该枚** $X$ 的全场律以 $1/2+\delta$ 固定。
6. 记 $\rho_u$ 为去掉底态后 $Q u$ 的 $T-\lambda$ 谱测度。则 $\rho_u((2,\infty))=0$。

等价条件只保证所选切线的结论。没有从非空紧不变子集含一个固定点推出 C。也没有预先假设最低本征空间一维。

## 两阶微扰

先给可直接使用的谱和式。令 $L=T-\lambda$，$D=(Q-\lambda)u$。对全部本征空间 $P=\mathbf1_{L=0}$，有 $PQP=\lambda P$，由同一最低值对 $T_x$ 的一阶驻定性再极化。故 $D$ 与该空间正交，$\rho_u$ 就是 $D$ 的谱测度。上页 (4) 取 $F=Q-\lambda$，给出
$$
  \boxed{\quad
     \int s\,d\rho_u=2\lambda,\qquad
     \int s^{-1}d\rho_u\le\lambda/2,\qquad
     \int\frac{(s-2)^2}s\,d\rho_u
                     \le 4(\lambda-\operatorname{Var}_u Q).
         \quad}                                                     \tag{1}
$$
说明第二式。取 $x=1+t$，将 $T_x-\lambda$ 的非负型应用于 $u+tv$，$v$ 为任意型域波。二次项给
$$
            L[v]+2\Re\langle D,v\rangle+\lambda/2\ge0
$$
因 $Hu=(2\lambda-Q)u$ 且 $\langle u,Hu\rangle=\lambda$。此处 $u\in\operatorname{Dom}H$ 可从型本征式得到，因 $Qu$ 已是普通向量，有限长度图测试在质量图稠密。对 $D$ 用谱截断的负逆元作 $v$ 即证。末式是前两式相加再扣 $4\|D\|^2$。于是 $\operatorname{Var}_u Q\le\lambda$，取等时 $D$ 只在 $s=2$，第一式排除 $D=0$。反之若无 $s>2$，则第一式直接给 $\operatorname{Var}_u Q\ge\lambda$。这证实 1、2、6 的等价。

顺带，若 $\lambda<\delta$，则对所有最低单位波有
$$
         \inf_{X,u}\int_{s>2}(s-2)\,d\rho_u(s)>0 .                 \tag{2}
$$
因为全轴积分为 $2(\lambda-\operatorname{Var}_u Q)$，上页已有统一严格差。还可将 (2) 的区间缩成某一固定紧段 $[2+c,C]$。在收敛子列上 $Qu$ 强传递，由一致的指数矩及长度谱传递。$T$ 强预解给每枚连续紧窗的收敛。如无统一紧段，就沿增大穷尽的紧段抽一列，使极限波在 $s>2$ 的整个开段没有质量，矛盾。

## 高斯乘子

设 $B=[H,Q]$，在有界长度测试槽作型。$u$ 有一切所需指数图，见[分布稿 (4) 后](law.md)。用 $[[H,Q],Q]=-8Q$ 得
$$
 \begin{aligned}
      H e^{bQ}u&= e^{bQ}(H+b B-4b^2 Q)u,\\
      (T_x-\lambda)u_x
         &=\frac{1-x}{x}\, e^{(1-x)Q/2}
                                  \big(\lambda-Q+B/4\big)u .
 \end{aligned}                                                       \tag{3}
$$
第一式在局部型中对任意实参数成立。取大长度窗使两波都在共同紧带作多项式递推即可，参见 02 [局部计算 (4)][eigen]，域的论证相同。测试离开所加截断时用质量局域性。第二式对 $x>0$ 也可在左边按整个型域读。

$L D=B u/2$ 在局部型上，故条件 2 等价于 $(\lambda-Q+B/4)u=0$。局部型式若给 $LD=2D$，可在真长度上以大窗逼近图域，再按自伴性认定为本征式。于是 2 等价于 3，且同时成立于所有 $x$。由前页 (5) 与非负性，3 蕴含 4，4 又由单调性在两点之间处处取等，故得 3。

## 识别整枚调和波

条件 2 成立时 $W=e^{Q/2}u$ 有局部一阶图。取 (3) 的 $b=1/2$ 得 $H W=0$，包括零端在内。对任何有限长度的 $v$ 和实 $t$，
$$
                       \langle W,\cos(tM)v\rangle=\langle W,v\rangle .
$$
先用有全部质量图的有限长度测试，余弦有限传播允许在任意紧时间段用同一个长度截断，配对二阶导数为零，再由偶性。一般 $v$ 先用短时间余弦卷积逼近。由前页 (5) 有 $\|L_X(R)W\|\le\sqrt e R^\lambda$ 于 $R\ge1$。对任意 $\epsilon>0$，
$$
             h_X(1/R)=\sqrt{R K_X(R)}
                        \le C_\epsilon R^{-\delta+\epsilon}.
$$
这是将 t16x 最小指数下盖用于 $\sigma_{\log R} X$ 的 $1/R$，只用 $K$ 内封闭。因 $\lambda\le\delta$，取 $\epsilon$ 小于 02 余幂 $\eta$，则
$R^{-\eta}h_X(1/R)\|L_X(R)W\|\to0$。02 的 Liouville (4) 给 $W=c Z_X$，$c\ne0$。于是 $e^{-Q/2}Z_X$ 是真本征波。由该端单波判据，整场固定且指数为 $1/2+\lambda$。任何 $K$ 内固定点的指数减半都至少为 $\delta$，故 $\lambda=\delta$。这证 5。反向用参考高斯公式直接有 3。

**范围**　(1)–(3) 只查一枚最低波的单次长度平方跃迁，未排除 $s>2$ 的跃迁。若能对每条实际切线都找到 $e^{-Q/2}Z_X$ 的本征式，则接 02 全格距步骤。这里仅在全局最低值处从跃迁判到一条切线。

[unique]: ../../20261211-ising-c4-02-entropy/glancing/liouville.md
[eigen]: ../../20261211-ising-c4-02-entropy/glancing/eigen.md
