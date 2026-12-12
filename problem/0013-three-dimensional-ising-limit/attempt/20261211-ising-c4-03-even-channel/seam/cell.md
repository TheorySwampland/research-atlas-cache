# 用反向零旋转合并横格

ising-03，Lacia。2026-12-12 UTC，条件证明。使用[法向壳的纵向积分 (1)](mellin.md)、[两侧有界逼近 (1)–(4)](pair.md)及其上游。另用 08 [换位稿的反向零旋转](../../20261211-ising-c4-08-even-spectrum/pencil/modulation.md#高法向动量的换位)。全篇取同一实际切线的有限中心窗，$x$ 是一枚固定的推进 Gaussian 测试，横窗可以在整个轴上平移。本文只需同一枚窗用于全部标签。

## 从低密度到法向壳

记
\[
        d_x(t,s)=\sup_c\mathbb E_x
                         \min(1,t\mathsf L([c-s,c+s])) .
\]
对 $0<\lambda_0\le1$，假设每个固定 $n>0$ 有
\[
 d_x(t,s)\le C_{x,n}(\log(1/s))^{-\lambda_0}
                         \min\{(st)^{1/5},(st)^{3/5}\}
     \quad\left((\log(1/s))^{-n}\le st\le(\log(1/s))^n,\ s\ll1\right).
                                                                    \tag{1}
\]
此外对全部 $s,t>0$ 均有 $d_x(t,s)\le C_x st$，由[平移稿的密度界](translate.md#远处的剖面能量)得到。则对每个 $d<\lambda_0/2$ 和固定紧区间 $K$ 有
\[
  \boxed{\quad
     \sup_{c,\ \operatorname{supp}f\subset c+K,\ \|f''\|_2\le1}
             A_0^{5/6}\|\mathbf1_{\{A_0\le a\le2A_0\}}H_f x\|
                             \le C_{x,K,d}(\log A_0)^{-d}
                                 \qquad(A_0\ge2).
       \quad}                                                        \tag{2}
\]
$A_0$ 为法向频率，$f$ 光滑紧支。取右楔起步的测试，反侧用楔反射。以下 $A,A'$ 仍为两楔代表，$R_x=A'-A$。令
\[
      A_0=P^3,\qquad \delta=P^{-3},\qquad T=\log P,\qquad
           l=L/P,\qquad r=\sqrt{\delta L}=P^{-1}\sqrt l .
\]
由纵向积分稿 (1)，需控制 $\int\|E R_x J_L(g)\|\,dL/L$。这里 $E$ 是 $A_0\le a\le2A_0$ 的投影。$g$ 支在 $c+K'$，$K'$ 固定，$\|g\|_2\le1$。$L>P T^8$ 直接由该稿的末行付 $O(T^{-2})$。所余
\[
                    P^{-3/2}\le l\le T^8 .
\]

## 移到无穷远的横窗

先在上述范围排除 $|c|>P^{2/3}$。置 $H=P^{1/48}$，在 $J_L$ 中将 $-u/\delta,v/L$ 都以光滑窗截到 $[1/(2H),2H]$，在 $[1/H,H]$ 恒一。记截后算子为 $B$，即 $B\Omega$ 为截后向量。截去的图误差为 $O_n(P^{-n})$ 对任意固定 $n$ 成立。这里直接在原单位用[两侧稿 (2)](pair.md#不微分横向振幅的图界)，$\|g\|_1\le C_{K'}$，各固定阶时间导数和积分长度只付 $P$ 的固定幂，对数 Gaussian 尾支付任意幂。横移不增加常数。于是 $B$ 从固定足够高的能量图到 Hilbert 空间的代价至多为 $P$ 的固定幂。

将原测试的右楔有界代表 $A$ 在推进参数 $|\tau|\le\log H$ 截为 $A_H$。算子范数和作用在真空后的各固定能量图误差都是 $O_n(P^{-n})$，因推进带来至多固定指数，尾部是 Gaussian。截后支撑满足 $|u|+|v|\le C H$，横坐标有固定上盖。它与 $B$ 的支撑类空，因为
\[
             2|\Delta u\,\Delta v|\le C H^2(1+L)
                              =o(P^{4/3}) .
\]
$A'$ 则在对楔，与右楔的 $B$ 对易。由共同域上的从属性及 $A\Omega=A'\Omega$，
\[
      R_x B\Omega=B(A-A_H)\Omega-(A-A_H)B\Omega .
\]
故 $\|R_x J_L\|=O_n(P^{-n})$，可在整个上述对数段积分。以下取 $|c|\le P^{2/3}$。

## 单格估计和格数

令 $c_i=ir,\ i\in\mathbb Z$。用光滑单位分割将 $g$ 拆成 $g_i$，支在 $|y-c_i|\le 2r$，重数有界。取 $e_i=2\|g_i\|_2$，忽略零项。写
\[
     h_i(z)=\frac{\sqrt r}{e_i}g_i(c_i+r z),\qquad
                 \|h_i\|_1\le1,\qquad\sum_i e_i^2\le C .
\]
在 $Y=X_{[r]}$ 及相应的逐标签版本，用两侧稿的 $\rho_*,\phi,h_i$ 得 $w_i$，另有 $N_Y w_i$。以 $U_i$ 表该稿的换元和平移。由应力的三次量纲、体积换元 $r^3$ 及 $yy$ 分量在纵向推进下不变，
\[
 \begin{aligned}
       J_L(g_i)&= e_i l^{-1/4} U_i w_i ,\\
       (N-c_i a)J_L(g_i)
                  &=e_i l^{-1/4}\,(r/\delta)\,U_i N_Y w_i .
 \end{aligned}                                                       \tag{3}
\]
首行系数是 $P^{-1/2}r^{-1/2}=l^{-1/4}$。次行由位移后的向量场
$(y-c_i)\partial_u+v\partial_y$ 换到新单位时两项均乘 $r/\delta=L/r$ 得到。

$N$ 与 $a$ 强对易，取 $Z=N/a$ 在 $a=0$ 处补零。对任一有限组 $v_i$ 有
\[
      \left\|\sum_i v_i\right\|^2
           \le C\sum_i\left(\|v_i\|^2+
                       r^{-2}\|(Z-c_i)v_i\|^2\right).               \tag{4}
\]
对 $Z$ 作谱分解，逐点在和式中用 Cauchy，因
$\sup_z\sum_i(1+|z/r-i|^2)^{-1}<\infty$。代 $v_i=E R_x J_L(g_i)$，$E$ 上 $a^{-1}\le\delta$，$[N,R_x]$ 和 $[a,R_x]$ 有界。于是
\[
  r^{-1}\|(Z-c_i)v_i\|
       \le e_i l^{-1/4}
          \left(\|R_x U_i N_Y w_i\|+
                       C_x\frac{\delta}{r}(1+|c_i|)\right) .
\]
只在真空波上用了 $N_Y$，对 $R_x$ 的导数由两代表的 Poincaré 光滑性得到。由 (3)、(4) 和[两侧稿 (4)](pair.md#搬回原单位)，对任意 $R\ge2$、$n\ge1$，
\[
 \boxed{\quad
   \| E R_x J_L(g)\|
       \le C_{x,n}l^{-1/4}
          \left[
            R^{-n}+R^2\delta+R\sqrt{d_x(C R L,C R r)}
                        +P^{2/3}\delta/r\right] .
        \quad}                                                       \tag{5}
\]
常数用共同上盖，未将变化的 $c_i$ 按格数相加。最末项乘 $l^{-1/4}$ 后为 $P^{-4/3}l^{-3/4}$，在所余区间以 $dl/l$ 积分至多 $C P^{-5/24}$。

## 三个纵向范围

先取 $P^{-3/2}\le l\le T^{-8}$。用 $R=2l^{-1/32}$ 及 $d_x(t,s)\le C_x st$。因 $Lr=l^{3/2}$，(5) 中扣掉末项后，上盖为
\[
       C_{x,n} \big(l^{n/32-1/4}
                     +P^{-3}l^{-1/4-1/16}+l^{1/2-1/16}\big).
\]
取 $n\ge32$，这段积分为 $O(T^{-2})$。

在 $T^{-8}\le l\le T^8$ 上令 $R=T^\eta$，$\eta>0$ 任意固定且充分小。$\log(1/(C R r))\asymp T$，而 $C^2 R^2 Lr=C^2 T^{2\eta}l^{3/2}$ 在 $T$ 的固定幂段中，故 (1) 可用。将 (5) 中的第三项连同 $l^{-1/4}$ 写为
\[
   \begin{cases}
       C_{x,\eta} T^{-\lambda_0/2} R^{8/5} l^{1/5}, & l\le1,\\
       C_{x,\eta} T^{-\lambda_0/2} R^{6/5} l^{-1/10},& l\ge1 .
   \end{cases}
\]
两边分别用最小值中的 $3/5,1/5$，并不需要 $R^2 l^{3/2}$ 同时位于一的指定一侧。故积分至多 $C T^{-\lambda_0/2+8\eta/5}$。取 $\lambda_0/2-8\eta/5>d$，再取 $n$ 使 $n\eta>4$，前两项积分至多 $C T^{-2}$。连同开始的大 $L$ 尾，这证明 (2)。

本页保留了对一整枚固定宽度平移窗的上确界，未在 (5) 对单格上界作绝对值相加。$Z$ 的逆能量只在 $E$ 后出现，因此未给能量靠近零的全波求逆。
