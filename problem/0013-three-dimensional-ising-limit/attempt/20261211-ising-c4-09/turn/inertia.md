# 共同背景中按局部谱隙精确相加的计数

ising-max-09 子任务，Lacia。候选。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的实际磁切线 $Z$ 的正常数倍，非负有界紧支体窗。沿用 [01 共同背景 (1)、(8)][packet]（`d1ba848f`）、[分区留数 (1)][pick]（`be4ad611`）、[实背景矩阵 (7) 前][local]（`d1ba848f`）、[二窗矩阵 (4)–(5)][block]（`8c96905c`）、[实零集 (1)–(2)][phase]及[严格法向 (1)][remote]（均 `a3d41afe`）。各自上游仍按候选。对每个具体有限表先传一次矩阵估计，不要求多个窗共享一个矩阵。

## 带背景的倒根

记 $M(v)=E e^{i Z(v)}$，$F(v)$ 是正射线首根倒数，$K_B(h,k)=-D_hD_k\log M(B)$ 在非根处只取对数导数。设 $D\ge0$、$F(D)<1$，$A_i\ge0$ 非空，$1\le i\le m$。定义
$$
 \begin{aligned}
     A_S&=\sum_{i\in S}A_i,\qquad
     \mathcal L_S=\{1/t:t>0,\ M(D+t A_S)=0\},\\
     n_S(x)&=\#\{y\in\mathcal L_S:y>x\},\qquad
     U_{ii}=0,\quad U_{ij}=\sqrt{K_D(A_i,A_j)}\quad(i\ne j).
 \end{aligned}
$$
根按重数，单标 $i$ 代替 $\{i\}$。$K_D\ge0$ 用 [01 分区留数][pick]所用的实移 Pick 性即可。记 $u=\|U\|_{2\to2}$，$d_i(x)=\operatorname{dist}(x,\{0\}\cup\mathcal L_i)$，$d(x)=\min_i d_i(x)$。则对任意 $x>0$ 有
$$
    \boxed{\begin{aligned}
       y\in\mathcal L_S&\quad\Longrightarrow\quad d(y)\le u,\\
       d(x)>2u&\quad\Longrightarrow\quad
                    n_S(x)=\sum_{i\in S}n_i(x)
                                   \qquad(\text{每个 }S).
    \end{aligned}}                                                  \tag{1}
$$
第二行允许所有局部试验都已经越根。这里不把 $m$ 条窗的协方差直接相加。第一行用同一个 $U$ 控制任意子集的谱隙，再逐个加入一份，只需一行的二次范数。由于 $F(D)<1$，从 $D$ 沿正方向走到 $D+A_S/x$ 所经过的根数，在终点不是根时恰是从零沿正径向走到同一点的根数，见[连续相位 (1)–(2)][phase]。对有界体窗逐行正磨光，由[严格法向 (1)][remote]的共同紧支、共同有界振幅版本及二点可积性传回。

## 过根后的分区留数

取 $y\in\mathcal L_S$。若 $d(y)=0$ 即可，以下设 $d(y)>0$。在 $D+A_S/y$ 取正零面法向 $\alpha$，写 $a_i=\alpha(A_i)>0$。若 $S$ 只有一枚指标，无需证明。给 $i\in S$，令 $B_i=D+A_i/y$，取任意 $b_j>0$ 于 $j\in S\setminus\{i\}$。考虑
$$
 L(z)=-D_{A_i}\log M\left(B_i+
        \frac1y\sum_{j\in S\setminus\{i\}}
                \frac{z}{b_j+(1-b_j)z}A_j\right) .
$$
与[分区稿 (1)][pick]相同，$L$ 是上半平面 Pick 函数。在此只要 $B_i$ 为实非根，允许已经越过多个根。具体地，每个分式保持上半平面。在有限图上各站实移后的虚角仍在同一闭半平面，先加任意小的严格虚部，Lee–Yang 给对数负导数虚部非负。撤辅助量及传到切线时分母不恒零，由 $M(B_i)\ne0$ 在零处给出，故 Hurwitz 保持半平面内无零。该论证不使用 $M(B_i)>0$。

在一处按 $1/(1-z)$ 计的极点质量为 $y a_i/(\sum_{j\ne i} b_j a_j)$，零处的导数为 $y^{-1}\sum_{j\ne i}K_{B_i}(A_i,A_j)/b_j$，此节求和只取 $S$。前项至多后项，因 Pick 正测度表示。优化所有 $b_j$ 得
$$
             y\sqrt{a_i}\le\sum_{j\ne i}
                              \sqrt{K_{B_i}(A_i,A_j)a_j}.
$$
再看 $s\mapsto-D_{A_j}\log M(D+s A_i)$，同样为 Pick。其正实极点只可能在 $1/\mathcal L_i$，非正极点为负，零处非根。比较 $s=1/y$ 与 $s=0$ 的导数，测度中每个正极点 $1/\lambda$ 的倍率为 $y^2/(y-\lambda)^2$，负极点至多一，线性项不变。因此
$$
          K_{B_i}(A_i,A_j)\le (y/d_i(y))^2 K_D(A_i,A_j),
             \qquad
          d_i(y)\sqrt{a_i}\le\sum_{j\ne i}U_{ij}\sqrt{a_j}.        \tag{2}
$$
乘 $\sqrt{a_i}$ 求和即得 (1) 第一行。尤其每个子集的正倒根离 $x$ 至少 $d(x)-u$，由距离函数为一 Lipschitz。

## 每次只加一个指标

取 $i\notin S$，先将 $S$ 作一整窗。对 $M(D+s A_S+t A_i)/M(D)$ 用 [01 实移二元表示][local]。在实稳定多项式逼近上有实对称块矩阵
$$
         T=\begin{pmatrix}E&Q\\Q^*&L\end{pmatrix},
           \qquad \det(I-T\operatorname{diag}(sI,tI)).
$$
两份对角块与全矩阵的正谱趋于 $\mathcal L_S,\mathcal L_i,\mathcal L_{S\cup\{i\}}$，在每个固定正阈值附近按根计。混合对数导数给
$$
       \|Q\|_{\rm HS}^2\longrightarrow K_D(A_S,A_i)
                    =\sum_{j\in S}U_{ij}^2\le u^2 .               \tag{3}
$$
这些极限只用每次固定试验及紧开收敛。在有限图上先保留因子 $e^{iZ(D)}$，对其余两个变量作 [01 二元逼近 (4)–(5)][block]，常数项按该图 $M(D)$ 除回。整体翻号给实系数，Lee–Yang 与非零常数项给实稳定性，无需正负谱成对。按各条射线在零附近一致无零，故正倒根不会逃到正无穷。逼近只需读出 $x$ 以上的个数和靠近 $x$ 的空隙。

若 $d(x)>2u$，充分晚的对角矩阵 $\operatorname{diag}(E,L)$ 在 $x$ 处的谱隙严格大于 $\|Q\|_{\rm op}$。正谱由 (2) 给出，非正谱离 $x$ 至少 $x$。将副对角块同时乘 $[0,1]$ 内参数，惯性不变，所以 $x$ 以上的计数相加。传回并对 $\#S$ 归纳，得到 (1) 第二行。此处不会按份数把间隙逐次扣掉，每一次的子集空隙都由 (2) 从各单团重新取得。

## 避免在每个局部第一根附近选统一阈值

设 $f=D+\sum_i A_i$，$F(f)\le1$。给 $0<\eta<1$，要求
$$
            F(D)\le1-\eta,\qquad
                \lambda_2(D+A_i)\le1-\eta\quad(1\le i\le m).
$$
在较大的背景 $D_* = D/(1-\eta/2)$ 上定义 $U_*$，仍以 $A_i$ 取两端，则有
$$
      \boxed{\quad \|U_*\|_{2\to2}<\eta/100
          \quad\Longrightarrow\quad
        \#\{j:\lambda_j(f)\ge1-\eta/20\}\le m .\quad}             \tag{4}
$$
这里的蕴含式只需上述两份谱余量。局部第一根可以任意靠近计数阈值。

置 $h=\eta/20$，$D'=D/(1-h)$，$A_i'=A_i/(1-h)$。在 $D'$ 处看单团的正倒根。第二枚至多 $(1-\eta)/(1-h)$。确实到 $t=(1-h)/(1-\eta)>1$ 为止，$D'+t A_i'\le (D+A_i)/(1-\eta)$，在严格较小的 $t$ 处可用 $\max(1,t)$ 作系数，整条路径至多过一根，端点按极限。若第一枚低于 $1-h$，保持该团，余下各团改用 $(1+4h)A_i'$。改后每个局部第一倒根要么低于 $1-h$，要么高于 $1+2h$，第二倒根都低于 $1-2h$。若无正根，保持该团即可。新矩阵系数逐项至多 $(1+4h)/(1-h)$ 乘 $U_*$ 的系数，因为 $D'\le D_*$，用首根前虚角混合系数的非负性，见 [01 局部 (6)][local]。新范数小于 $h/2$，故在 $x=1$ 用 (1) 得总计数至多 $m$，且终点非根。改后总窗逐点不低于 $f/(1-h)$，由正方向的穿越次序得 (4)，含原窗的等号点。

## 一个能除掉单枚误差的情形

仍用[近顶计数 (1)](number.md)的 $F(f)=1$，固定 $0<\kappa<1$。取任一最大份数 $m=P_\kappa(f)$ 的互不交限制窗 $A_i$，$D$ 取未分配的余窗。则有只依赖 $\kappa$ 的 $\eta>0$，使 (4) 之前的两项余量都成立。事实上 $F(D)<1-\kappa$，而 $D+A_i$ 中若能取出两份首根倒数各至少 $1-\kappa$ 的限制窗，就能使总份数增加。由[近顶计数 (1)](number.md)的固定两份推论，若 $\lambda_2(D+A_i)\to1$，则这两份必存在，矛盾。缩小 $\eta$ 使 $\eta\le\kappa$。

因此只要有一份这样的最大分配使 $\|U_*\|<\eta/100$，就得到
$$
               N_\delta(f)\le P_\kappa(f)
                   \qquad(0<\delta\le\eta/20) .                  \tag{5}
$$
不损失一枚，且常数不含 $m$。例如各团在 $Q_{r_i}(o_i)$ 内，$d_{ij}=|o_i-o_j|_\infty\ge\Lambda\max(r_i,r_j)$，$\Lambda\to\infty$。若有固定 $b>0$，在每个二幂 $s$ 和 $k\ge1$ 上
$$
     \sup_x g(s)\!
        \sum_{\substack{o_i\in Q_{4s}(x)\\
                2^{-k-1}s<r_i\le2^{-k}s}} |A_i|
                           \le C 2^{-b k},
$$
就由 [01 共同背景 (8)][packet] 得 $\|U_*\|\to0$，在该式以 $D_*$ 为背景，$F(D_*+\sum_i A_i)\le 1/(1-\eta/2)$。这里严格的指数只需对在该档有邻团的指标成立。

若给定 $F_Z\le F_W$ 且 $F_W(f)=1$，对 $f/F_Z(f)$ 用上式的 $Z$ 侧条件，则 $\lambda_{j,Z}(f)\ge1-\delta$ 推出 $W$ 的**同一**排名倒根至少 $a/(2-a)$，$a=(1-\kappa)(1-\delta)$，由[近顶计数 (8) 的分配下盖](number.md#传到两场的计数)。这不要求 $j$ 有界。

## 接续点

(1)–(5) 没有保证一般最大分配有小的 $\|U_*\|$。若存在只缺一枚的反例列，固定 $\kappa$ 后每份最大分配在共同背景上都必须留下非小的非对角算子范数。可进一步追究造成该范数的是局部第一根本身，还是去掉这一根以后仍有足以改变惯性的通道。不能只用平方和的相对误差将 (5) 宣称为无条件成立。本页未证明 Comparator C。

[packet]: ../../20261211-c4-01-dilation-order/audit/packet.md
[pick]: ../../20261211-c4-01-dilation-order/rank/local.md
[local]: ../../20261211-c4-01-dilation-order/terminal/local.md
[block]: ../../20261211-c4-01-dilation-order/rank/block.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
[remote]: ../../20261211-scale-rigidity/zero/remote.md
