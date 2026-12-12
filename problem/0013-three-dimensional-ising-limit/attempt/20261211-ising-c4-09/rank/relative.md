# 交叉压差控制全部排名与分块剂量

本端 ising-09，Lacia。候选推导。接 01 端[两窗表示与前缀序 (1)–(5)][block]、[交叉行列式 (3)][cross]及[单根传递][simple]。只用单场，不用两场比较或同窗三次严格差。前半适用于固定有限零场二体铁磁图，允许各份正窗重叠。原格取有限支撑，题定三维实际磁切线的任意正倍数取非负有界紧支体窗。法向式只在所读根单纯时使用。

## 结论

写 $F$ 为第一正根倒数，$\lambda_j$ 为所有正根倒数，按非增计重。$M(v)=E e^{i X(v)}$，在首根前记 $P(v)=-\log M(v)$。令
$$
       v=\sum_{i=1}^n v_i,\qquad F(v)<1,\qquad
              D=P(v)-\sum_i P(v_i).
$$
$D\ge0$ 且对各份非负源单调，见[虚源正系数][positive]。可去掉空窗。令 $x_j=\lambda_j(v)$，$y_j$ 为各份 $\lambda(v_i)$ 的降序并表。

* 对全部排名同时有
  $$
       \boxed{\quad
         \sum_j\left(\frac{1-x_j}{1-y_j}-1
                  -\log\frac{1-x_j}{1-y_j}\right)\le D .
       \quad}                                                       \tag{1}
  $$
  因而 $D$ 充分小时，$\sum_j[(x_j-y_j)/(1-x_j)]^2\le C D$，分母换成 $1-y_j$ 或读 $\sum_j|\log((1-x_j)/(1-y_j))|^2$ 亦可。
* 给各份指定 $0\le h_i<1$ 且 $F(v_i/(1-h_i))\le1$。可将每个 $h_i$ 取为任意有界可测函数，先要求上确界严格小于一。若 $2D<1$，则
  $$
      \boxed{\qquad
         F\left(\sum_i\frac{v_i}{1-T h_i}\right)\le1,\qquad
                             T=1-\sqrt{2D} .
      \qquad}                                                       \tag{2}
  $$
  $D>0$ 时结论严格。常数不含份数。各份可以分别升到自己余量允许的位置，再按**倒数剂量中的位移**统一缩短同一比例。
* 记 $\alpha_j(u)=D_u\log\lambda_j(v)$，$\alpha_j(v)=1$。有
  $$
      \boxed{\begin{aligned}
       T\sum_i\alpha_j(h_i v_i)&\le 1-\lambda_j(v),\\
       \sum_i\alpha_j(v_i)(F(v)-F(v_i))
          &\le F(v)-\lambda_j(v)
                      +\frac{\sqrt{2D}}{1-\sqrt{2D}}(1-\lambda_j(v)).
      \end{aligned}}                                                \tag{3}
  $$
  第二行用 $h_i=1-F(v_i)$ 即得。只要 $F(v)-\lambda_j(v)$ 小于 $1-\lambda_j(v)$ 的小量，整个排名的法向便集中到保留原余量相对精度的子窗。

## 根表

取 $\varphi(x)=-\log(1-x^2)$。有限图、固定有限支撑的原格各窗均有
$$
                P(v)=\sum_j\varphi(\lambda_j(v)).
$$
这是 Lee–Yang 乘积，无高斯项。在实际切线可先传任意有限前缀的不等式再增加前缀，或用[块矩阵稿的总平方代价][block]所引的严格次二次增长。按该稿 (1) 前缀支配与 Abel 求和，
$$
              \sum_{j\le k}\varphi'(y_j)(x_j-y_j)\ge0 .
$$
$\varphi=-\log(1-x)-\log(1+x)$，两项均凸。故每项扣掉切线后的余量非负，且由第一项单独给出 (1) 左端的相应项。令 $k\to\infty$ 得 (1)。若 $D$ 充分小，逐项 $z=(1-x_j)/(1-y_j)$ 均在 $[1/2,2]$ 内，$z-1-\log z$ 在该区间与 $(z-1)^2$ 双向可比。固定表先传有限项时也可用每份余量非负、总和至多为 $D$，不会遇到无穷表之间直接相减。

## 一边升剂量，另一边固定

给定两组正窗，第一组沿
$$
                A_s=\sum_{i\in I}\frac{v_i}{1-s h_i},
                        \qquad 0\le s\le R\le1
$$
移动，第二组 $B$ 固定。写 $A=A_0$。设 $F(A+B)<1$、$F(A_R)\le1$，令
$$
           L(A,B)=1-\frac{M(A+B)}{M(A)M(B)}
                   =1-\exp\big(-(P(A+B)-P(A)-P(B))\big).
$$
对 $0\le s<R$，若右侧严格小于一，则
$$
   \boxed{\quad
         F(A_s+B)<1,\qquad L(A_s,B)\le \frac{R}{R-s}L(A,B).
   \quad}                                                          \tag{4}
$$

先取有限图。若有位置相关的 $h_i$，先按其值将各份细分。用二元多项式逼近
$$
              M(A_s+t B)
$$
并清掉 $s$ 的分母。具体地，每个非零格站份额 $p$、相应 $h$ 用 $(1-sh+i p\sigma/N)^N$，$B$ 的各份用 $(1+i t p\sigma/N)^N$，相乘取期望。忽略的清分母因子仅与 $s$ 有关，在下述比值中全部约掉。全局翻号给实系数，$\Im s,\Im t>0$ 时 $1/(1-sh)$ 的虚部非负，故按[二元实稳定近似][block]同一 Lee–Yang 论证，所得多项式实稳定。边界站先取极限，原点值趋于 $M(A)>0$，排除恒零。

按[二元表示 (5)][block]，用多项式除以自身原点值后表示为
$$
        \det\left(I-
            \begin{pmatrix}D_1&Q\\Q^*&D_2\end{pmatrix}
                 \operatorname{diag}(sI,tI)\right).
$$
矩阵可随近似变化。取任意 $s<R'<R$，$L_0>0$。在 $[-L_0,R']$ 上 $M(A_u)>0$。确实 $F(A_{R'})<1$，若有非零活动剂量由正窗严格单调得到，若无则本段平凡。也可先略减小 $A$ 保留余量，最后送回。$M(A+tB)$ 在 $0\le t\le1$ 上同样严格正。由未清分母的复紧开收敛，充分晚有
$$
              -1/L_0<D_1<1/R',\qquad D_2<I
$$
按算子序理解。置 $U=(I+L_0 D_1)^{-1/2} Q (I-D_2)^{-1/2}$，记清分母多项式为 $p_N$。Schur 补给
$$
 \begin{aligned}
    \mathcal R_N(u)
      &=\frac{p_N(u,1)p_N(0,0)}{p_N(u,0)p_N(0,1)}\\
      &=\det\left(I-u(I-D_2)^{-1/2}Q^*(I-u D_1)^{-1}
                                         Q(I-D_2)^{-1/2}\right).
 \end{aligned}
$$
因此 $L_0\|U\|_{\rm HS}^2\le\mathcal R_N(-L_0)-1$。由 $A_{-L_0}\le A$ 以及交叉压差单调，
$$
       \lim_N\mathcal R_N(-L_0)
            =\frac{1-L(A_{-L_0},B)}{1-L(A,B)}
                                \le \frac1{1-L(A,B)} .
$$
在 $0\le u\le s$ 上，被减的正矩阵迹至多为
$$
       \frac{s(R'+L_0)}{L_0(R'-s)}
                       \big(\mathcal R_N(-L_0)-1\big).
$$
用的是 $(1+L_0 x)/(1-u x)\le(R'+L_0)/(R'-u)$，$-1/L_0<x<1/R'$。迹小于一时行列式至少为一减去该迹。先送近似极限，再送 $L_0\to\infty$ 和 $R'\uparrow R$，得到
$$
        \frac{M(A_u+B)}{M(A_u)M(B)}
              \ge 1-\frac{R}{R-s}L(A,B)
                                    \quad(0\le u\le s).
$$
在 (4) 的严格前提下，前面有限参数即可使迹严格小于一，因极限上盖为 $sL(A,B)/((R-s)(1-L(A,B)))<1$。沿路无零，故从首根前一直留在首根前，得到 (4)。从有限图传到原格或切线，先在 $R'<R$ 内用固定试验的严格余量，按[二元传递][block]用格胞份额与有限表传递。可测 $h_i$ 先用下方简单函数一致逼近，$h_i$ 的上确界严格小于一保证各段的剂量逼近。为避免任何端点处严格单调性问题，可在应用前先把 $A$ 略微缩小，对所有 $u\le s$ 传最后一式，再恢复 $A$。

## 合并全部份额

对份数归纳。单份时 (2) 正是前提。将其余表任意分为两份非空子表 $A,B$，写 $D_A,D_B$ 为各自内部交叉压差，
$$
               D_\times=D-D_A-D_B=P(A+B)-P(A)-P(B).
$$
有 $D_A,D_B,D_\times\ge0$，且 $L(A,B)=1-e^{-D_\times}$。令 $R_A=1-\sqrt{2D_A}$、$R_B=1-\sqrt{2D_B}$，按归纳假设两组各自伸到 $R_A,R_B$ 时首根倒数至多一。若 $D_\times>0$，则 $T<R_A,R_B$，且
$$
 \begin{aligned}
       (R_A-T)(R_B-T)
         &=D_\times+
                   (\sqrt D-\sqrt{D_A}-\sqrt{D_B})^2\\
         &\ge D_\times> L(A,B).
 \end{aligned}
$$
于是先伸 $A$ 再伸 $B$，(4) 的两次乘数之积乘 $L(A,B)$ 仍严格小于一，得到 (2)。若 $D_\times=0$，对每个 $0\le s<T$ 仍可按 (4) 连续伸两组，交叉损失为零。送 $s\uparrow T$ 得非严格结论。在实际连通模型，非空两窗的交叉二点为正，$D_\times$ 至少是此二点，故多份非零时必为严格情形。一般图若有彼此无关的组，$D>0$ 时可选使 $D_\times>0$ 的分法，因为某一非负跨项严格为正。

## 倒数中的任意方向

给单窗 $v$ 和可测 $0\le h<1$，先令其上确界严格小于一。若 $F(v/(1-h))\le1$，则每个正排名的单根都满足
$$
            \boxed{\quad
                   \lambda_j(v)+D_{hv}\log\lambda_j(v)\le1 .
            \quad}                                                 \tag{5}
$$
在 (2) 用按份额平均的 $\bar h=(\sum_i h_i v_i)/v$，有 $v/(1-T\bar h)\le\sum_i v_i/(1-T h_i)$，因倒数凸。用 (5) 得 (3)。

为证 (5)，先在有限图取有限份 $p$ 及其 $h$，对
$$
                        M\left(\sum\frac{p}{x+z h}\right)
$$
用因子 $(x+z h+i p\sigma/N)^N$ 相乘取期望。对 $\Im x,\Im z>0$，各站角的虚部同为非正，用 Lee–Yang 的另一半平面。故所得多项式实稳定，最高齐次项为 $\prod(x+z h)^N$，总次数恰为 $x$ 的次数。其根可用实对称仿射铅笔表示成
$$
                         \det(xI+z H-L),\qquad 0\le H\le I .
$$
下面说明这个阶数和正定性。用[块稿的二元实稳定表示][block]，必要时先平移 $x$ 使常数项非零，得到常数倍的 $\det(C+x A+z B)$，$A,B\succeq0$。在 $\ker(A+B)$ 上把 $C$ 的压缩分成可逆部分和核。对可逆部分取 Schur 补，只改常数矩阵。剩下的零块只同 $\ker(A+B)^\perp$ 有常数交叉块，此交叉块必须列满秩，否则行列式恒零。在正交补中取其列空间为一组坐标，沿零块各行再各列展开，所得是非零常数乘其余坐标上的压缩行列式。这时 $A+B$ 正定，阶数就是总次数，故 $x$ 的最高次项又保证 $A$ 正定。作合同变换使 $A=I$，撤去平移。与最高齐次项比较，$H$ 的特征值正是各份 $h$ 的相应重复，因而 $0\le H\le I$。

在 $z=0$ 取趋于指定正根倒数的本征值 $x_j$ 及单位本征向量 $u_j$。设 $x_j(z)$ 是该简单分支。则
$$
               x_j(0)-x'_j(0)
                 =\langle u_j,(L+H)u_j\rangle
                 \le \lambda_{\max}(L+H).
$$
右端是 $z=-1$ 时的最大 $x$ 根。这里对**每枚**本征向量取 Rayleigh 商，没有把最大根的凸性套在第 $j$ 个分支上。最大根上极限至多为一。确实 $x>1$ 时 $v/(x-h)$ 在首根前，由 $F(v/(1-h))\le1$ 及 $h\ge0$ 得 $F(v/(x-h))\le1/x$。清分母因子此处非零，而近似的最大根又由 $\lambda_{\max}(L)+1$ 一致上盖。故可在每个远离一的闭段用紧开收敛排除实根。

最后在 $z=0$ 的指定简单根附近，清分母因子非零，任意固定排名及这一分支的导数由单根传递。对原函数隐微分得 $x'_j(0)=-D_{hv}\log\lambda_j(v)$，由此得到 (5)。原格和切线按每一张固定试验及有限方向表取极限，$h$ 用简单函数逼近，单根的导数用有界密度下的二点连续性传递。没有要求不同排名、不同方向表或不同格距共享一枚铅笔。

(5) 本身允许 $h$ 有负值。若 $h\ge-C$，把 $v,h$ 换成 $v/(1+C),(h+C)/(1+C)$，目标窗不变，乘回即得。等价地，若正窗 $w$ 与 $v$ 的比值有正上下盖，则
$$
           \lambda_j(v)\le F(w)\,\alpha_j((v/w)v).
$$
这只拓宽了单窗的 (5)，在多组伸长 (2) 中仍使用非负的 $h_i$。

## 磁荷导数的同一读法

实际磁切线上再读 $J=J_X$。置 $A=DJ(v)[v]/J(v)$，$\xi(u)=DJ(v)[u]/DJ(v)[v]$。仍在 (2) 的条件下有
$$
      \boxed{\quad
         T\sum_i DJ(v)[h_i v_i]\le J(v),\qquad
           \sum_i \xi(v_i)(1-F(v_i))\le\frac{1}{T A}.
      \quad}                                                       \tag{5a}
$$
这里 $\xi$ 直接作用在子窗，若以乘子为方向则读 $\xi(wv)$。先取有限值的 $h_i$。函数 $L(z)=J(\sum_i v_i/(1-z h_i))$ 为 Pick 函数，在 $(-\infty,T)$ 实全纯且非负。确实每个分式给上半平面取值，零速度份额可按边界值处理，见[位置折扣 (1)](mask.md#逐点价格)。在 $T$ 左侧若需严格余量，可将全部份额先同乘 $1-\epsilon$，用 (2) 及限制单调性，最后在零点的读数中送 $\epsilon\downarrow0$。原点实移表示
$$
       L(z)=L(0)+\int\frac{z}{1-xz}\,d\gamma(x)
$$
中 $\gamma$ 支在 $[0,1/T]$，总量为 $L'(0)$。故 $L(-a)\ge0$ 给 $L(0)\ge a L'(0)/(1+a/T)$。令 $a\to\infty$ 得第一项，方向的简单逼近保留此式。第二项取 $h_i=1-F(v_i)$。这一步不需要 $\lambda_j$ 单纯，适用于[接触叶](pulse.md#结论)上的实际 $Z$ 源。

## 每份的条件方向

在 (3) 取 $\zeta=\alpha_j$、$\Delta=1-\lambda_j(v)$，或在 (5a) 取 $\zeta=\xi$、$\Delta=1/A$。两者均有 $\zeta(v)=1$。写 $p_i=\zeta(v_i)$、$F_i=F(v_i)>0$，定义
$$
          e_i=\sup_{0\le w\le1}
                      \left(\frac{\zeta(wv_i)}{p_i}
                                    -\frac{F(wv_i)}{F_i}\right).
$$
零权项略去。则
$$
  \boxed{\quad
      \sum_i p_i\left[
         F(v)-F_i+\frac{F_i}{8}\,e_i\min(e_i,1-F_i)\right]
                 \le\frac{\Delta}{T}-(1-F(v)).
   \quad}                                                          \tag{5b}
$$
权重正是全窗方向落在各份的概率。$e_i$ 是它在第 $i$ 份的条件概率到正测度集合 $\{\beta:\,\beta(w)\le F(w v_i)/F_i,\ w\ge0\}$ 的全变差距离，按[分散窗的局部分离](island.md#从各盒读出近支撑)可见。这个距离公式只用单场的凸性与单根方向。

给每份取一个方向 $0\le w_i\le1$，使 $b_i=\zeta(w_i v_i)/p_i$ 不小于 $c_i=F(w_i v_i)/F_i$。令
$$
           a_i=\min\{(b_i-c_i)/4,1-F_i\},\qquad
           L_i=F_i\left(1+\frac{a_i c_i}{1-a_i}\right),
                   \qquad h_i=1-L_i(1-a_i w_i).
$$
由首根次可加和点态几何级数，
$$
        F(v_i/(1-a_i w_i))
               \le F_i+\frac{a_i}{1-a_i}F(w_i v_i)
               =L_i\le F_i/(1-a_i)\le1 .
$$
故 $h_i$ 可用于 (2)。并且
$$
      \frac{\zeta(h_i v_i)}{p_i}
         =1-L_i+a_i L_i b_i
         \ge 1-F_i+a_iF_i(b_i-c_i-2a_i)
         \ge 1-F_i+\frac{F_i}{8}(b_i-c_i)\min(b_i-c_i,1-F_i).
$$
用 (3) 首行或 (5a)，逐份趋近上确界即得 (5b)。例如 $D\to0$、$\Delta/(1-F(v))\to1$ 时，$\sum_i p_i e_i\to0$，若 $F(v)$ 有固定正下盖。确实 $F_i<F(v)/2$ 的项由第一项控制，其余用 $1-F_i\ge1-F(v)$，先对 $e_i$ 的任意固定正阈值作估计。

## 在一张穿源格上

用[相对余量稿](zoom.md)的单场条件，$F(v)<1$，任意 $r>0$，$d=g(r)J(v)$ 充分小。可以选一份边长 $r/4$ 的平移格，$v_i$ 为各格限制，满足
$$
      \boxed{\quad D\le C d^2,\qquad
           \sum_j\left(\frac{x_j-y_j}{1-x_j}\right)^2\le C' d^2 .
      \quad}                                                       \tag{6}
$$
确实以整窗均分磁荷 $\mu_v$ 平均平移。按[选壁 (3)](zoom.md#首根和低剂量)，可使每格的自身壁费之和至多为 $C d$，因为 $\mu_{v_i}\le\mu_v|_{C_i}$，这里只读首根前的 $v$。在固定格的原格近似上，条件于全部格壁的各归一消息为 $1+B_i$，$\sum_i\|B_i\|_\infty\le C d+o(1)$，且每个 $B_i$ 零均值。由最近邻条件独立，$M(v)/\prod M(v_i)$ 在格上等于 $E\prod(1+B_i)$。一次项全部为零，乘积距一至多 $C'd^2+o(1)$。固定各份后传极限并取负对数，得 (6) 首项，再用 (1)。同一张格对任何 $0\le u\le v$ 都可照用原来的 $C d^2$，因为其交叉压差只减。

故 (3) 给与全窗同一排名对应的各格法向的相对损失。特别首根有
$$
        \sum_i \alpha_1(v_i)(F(v)-F(v_i))\le C d(1-F(v)).
$$
(6) 也可对固定有限多个场和窗同时选择网格，按各自的 $d$ 归一后对壁费之和作一次平均。常数可依赖表数。没有从不同场各自的并表逼近推出两个场的等排名必来自同一格。

[block]: ../../20261211-c4-01-dilation-order/rank/block.md
[cross]: ../../20261211-c4-01-dilation-order/rank/cross.md
[simple]: ../../20261211-c4-01-dilation-order/terminal/measure.md
[positive]: ../../20261211-conformal-locality/choice/magnetic/delete.md
