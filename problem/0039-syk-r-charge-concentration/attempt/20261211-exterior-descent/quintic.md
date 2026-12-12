# 五次复形上的二次外乘

本节给出[三块构造](triple.md)的输入。在 $2m+3$ 维空间 $V$ 上取五次形式 $C$，记 $E^j=\Lambda^j V$，$H^j=\ker(C:E^j\to E^{j+5})/CE^{j-5}$。外乘省略楔号。若上同调支撑在 $[m,m+3]$，沿用上游的说法称 $C$ 为强五次形式。记这四层为 $A,J,K,T$。顶次外积给出 $A,T$ 及 $J,K$ 间的完美配对，因为外乘微分的转置是互补次数的同一微分，至多差一个符号。

**输入定理。** 在 $13,15$ 维均有非空系数开集，其上 $C$ 强，且可同时选二次形式 $L,M$ 及三次形式 $P$ 满足

$$
L:A\longrightarrow K\ \text{单射},\qquad
(L,M):J\longrightarrow T\oplus T\ \text{单射},\qquad
P:A\longrightarrow T\ \text{同构}.
\tag{1}
$$

特别地 $L:J\to T$ 满射，$M$ 在该映射的核上单射。下面证明两个二次条件，三次条件沿用上游已复核的定理。

## 所用旧结果

固定作者合作仓 `5a646ba5413b1417475c5390c95d6214da2c4bbd` 的同题分支。

* [第 169 项](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md#L701-L705) 的[证明第 7 节](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strong-quintic15-from-actual-psi-volume-repair.md) 与[张量表补正](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strong-quintic15-actual-psi-tensor-table-clarification.md) 给 $13$ 维强 $C$ 和三次 $P$，$P:H^5\to H^8$ 同构，同时给 $15$ 维强形式。该项列有两份独立全审。
* [第 215 项](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md#L1034) 的[三次同构定理](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strong-quintic15-full-cubic-port-isomorphism-oct4.md) 及[证书绑定更正](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strong-quintic15-full-isomorphism-oct4-certificate-binding-correction.md) 给 $15$ 维强 $C$ 和三次 $P$，$P:H^6\to H^9$ 同构。该项有完整审阅与另一次逻辑审阅，后者沿用第一次的系数核查。更正后目标签证脚本的 SHA-256 为 `8e30a026923fe30623d5cdcc4109f6c7ed31d51baec29fd144ebe5dd0713fe2a`。

这里按各自的复核等级引用，未重放旧稿的整条证书链。强条件开，因为有限复形的上同调维数上半连续。强条件下各层维数由剩余类欧拉数确定，从 $m$ 到 $m+3$ 依次为

| $\dim V$ | $A$ | $J$ | $K$ | $T$ |
| --- | ---: | ---: | ---: | ---: |
| $9$ | $75$ | $125$ | $125$ | $75$ |
| $13$ | $1000$ | $1625$ | $1625$ | $1000$ |
| $15$ | $3625$ | $5875$ | $5875$ | $3625$ |

特别地各次微分的秩固定，在此开集上 (1) 都是向量丛的开秩条件。只须分别给非空开集，再在全系数空间中取交。坐标投影把非空开集投为非空开集，例如可按被消去变量展开一个非零子式。

## 两条线性代数事实

对次数 $j$ 和二次形式 $L_1,\ldots,L_e$，考虑

$$
E^j\oplus(E^{j-3})^e\longrightarrow E^{j+5}\oplus(E^{j+2})^e,\qquad
(u,v_i)\longmapsto(Cu,L_i u+Cv_i).
$$

其核维数为 $\operatorname{rank} C_{j-5} + e\dim\ker C_{j-3} +\dim\ker((L_i)_i:H^j\to(H^{j+2})^e)$，其中 $C_s$ 表示在 $E^s$ 上外乘。事实上投影到 $u$ 的像正是联合核的全部闭代表。若某次特化满足 $C_{j-3}$ 单射且联合核为零，则联合单射在全参数空间的一非空开集成立。因为 $C_{j-3}$ 保持单射，第一项只能增大，整个核维数只能减小。此判据不要求特化时已经强。

再设旧五次微分 $d$ 延拓到若干辅助变量，取分次收缩 $i,\pi,h$，使 $di=\pi d=0$，$\pi i=1$，$dh+hd=1-i\pi$，$hi=\pi h=h^2=0$。可分裂每一次的闭链、边界及补空间得到，并保持辅助次数。设新增五次外乘 $F$ 至少升辅助次数 $a$，且辅助空间维数小于 $2a$。则 $d+tF$ 的上同调等于旧上同调上微分 $t\pi Fi$ 的上同调。具体地取

$$
i_t=i-thFi,\qquad \pi_t=\pi-t\pi Fh,\qquad h_t=h-thFh .
$$

由 $dF+Fd=0$ 及两次 $F$ 的项均消失，直接展开得到链映射等式、$\pi_ti_t=1$ 与 $(d+tF)h_t+h_t(d+tF)=1-i_t\pi_t$。对任一外乘 $R$，新上同调的作用因此可由 $\pi_t R i_t$ 在此小复形上计算。$t\ne0$ 时小复形的核和像固定，故可在这些固定子商上取 $t\to0$ 的极限，得到旧外乘在该子商上的作用。这里保留了 $\pi Fi$ 的入射像。

## 九维引理

在一般的九维强五次复形上，(1) 的两个二次条件成立。此外对一般的二次形式 $U,R,S$，

$$
U:A\to K\ \text{单射},\qquad
(R,S): A\to(K/UA)^2\ \text{单射}.
\tag{2}
$$

给出小整数子式证书 [quintic.py](quintic.py)。在本目录运行 `uv run python -B quintic.py` 可重算。外代数基的顶点从 $0$ 到 $8$，单项式权为顶点和模 $9$。记 $F(k,i,s)$ 按字典序列出次数 $k$、权 $i$ 的单项式，对第 $j$ 个赋整数系数 $(j+s)^{11}\bmod 1009$，$j$ 从 $1$ 开始。取

$$
C=F(5,0,2),\quad U=F(2,0,27),\quad R=F(2,1,41),\quad
S=F(2,-1,73),\quad C_1=F(5,-1,96).
$$

以下均为整数矩阵在素域 $\mathbb F_{1009}$ 上的检验，列按未知量顺序，行按方程顺序。每个外乘子块的行列按字典序，符号为左因子顶点大于右因子顶点的对数所给的符号。每一块从左到右扫列，将剩余行中首个非零主元交换到下一主元行，消去下方该列。表列出按选取顺序组成的子式，即主元之积。

* 强条件检验 $C:E^2\to E^7$，每权四列均满秩。这还迫使次数 $0,1$ 单射，只须乘到次数 $2$。对偶给出强条件。
* 商检验的未知量为 $a,b,c\in E^3$ 及 $u,v\in E^0$，方程为 $Ca=Cb=Cc=0$ 和 $Ra+Ub+Cu=Sa+Uc+Cv=0$，最后两个等号表示两式都为零。对 $a$ 的权 $i$，其余四个权依次为 $i+1,i-1,i+1,i-1$。列数为 $28$ 或 $29$，皆满秩。取 $a=0$ 给出 $U$ 单射，然后全系统给出 (2)。
* 联合检验的未知量为 $j\in E^4$ 及 $x,y\in E^1$，方程为 $Cj=0,\ Uj+Cx=0,\ Rj+Cy=0$，权依次为 $i,i,i+1$。每权 $16$ 列，除权 $1$ 秩 $15$ 外都满列秩。

| 检验 / 权 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 强 | 304 | 463 | 723 | 120 | 390 | 619 | 889 | 286 | 546 |
| 商 | 78 | 847 | 171 | 923 | 884 | 902 | 804 | 533 | 2 |
| 联合 | 812 | 334 | 998 | 965 | 732 | 268 | 359 | 950 | 464 |

记联合检验块为 $B_i$，令 $D$ 为 $C\mapsto C+tC_1$ 的导数从权 $1$ 到权 $0$ 的块。矩阵

$$
\begin{pmatrix} B_0&D\\0&B_1\end{pmatrix}
$$

按同一算法得到 $32$ 阶子式 $214$。因此导数把原矩阵的一维核单射到余核。将原矩阵分裂成可逆块与零块，消去可逆块后，剩余列的一阶项即此导数在余核的像。由此在 $\mathbb F_{1009}(t)$ 上全列秩，相应整系数多项式子式也在 $\mathbb C(t)$ 上非零。三个条件作为开集可同时实现。没有用模素数的秩亏推断特征零的秩亏。

## 从九维到十三维

先证 $L$ 底层单射。给九维强块添四个旁观变量 $X=\langle x_1,\ldots,x_4\rangle$，记 $\omega=x_1x_2+x_3x_4$。旧上同调张量 $\Lambda X$，以次数 $3$ 为相对零点。$L+\omega$ 从相对次数 $2$ 到 $4$，源为 $K\oplus XJ\oplus\Lambda^2 X A$。核中 $XJ$ 分量为零，因为 $\omega:X\to\Lambda^3 X$ 是同构。剩余 $k,b$ 满足 $\omega k+Lb=0$ 和 $\omega b=0$，再乘 $\omega$ 得 $k=0$，由 $L$ 单射得 $b=0$。上面的开性判据适用，$j=5$ 且 $C_2$ 单射。

再证联合条件。取不同的 $\lambda_1,\lambda_2$，令 $\nu=\lambda_1 x_1x_2+\lambda_2 x_3x_4$。取九维数据使 $(L,M)$ 在 $J$ 上联合单射，并对每个 $\lambda$ 使 $U_\lambda=M-\lambda L$ 与一对二次形式满足 (2)。这些开条件可相交，因为每个 $U_\lambda$ 都是满的线性参数。取 $\Lambda^3 X$ 的基 $\theta_r$ 对角化 $\nu\wedge(\omega\wedge)^{-1}$，每个特征值 $\lambda$ 出现两次，记对应的值为 $\mu_r$。分配相应那对二次形式给这两个位置，记为 $R_r$。

取实际五次形式 $C+tF$，其中 $F=\sum_r\theta_rR_r$。小复形中 $F$ 把 $A$ 单射到 $\Lambda^3 X K$，由任意一对的商单射可知。旧支撑在相对次数 $0,\ldots,7$，故 $t\ne0$ 时新 $H^3=0$，而 $H^6,H^8$ 分别为

$$
T\oplus XK\oplus\Lambda^2 XJ\oplus\Lambda^3 XA,\qquad
(\Lambda^2 XT\oplus\Lambda^3 XK\oplus\Lambda^4 XJ)/FA .
$$

用上述极限考察 $L+\omega,M+\nu$ 的联合核。设源四分量为 $t_0,h,b,k$。在辅助次数 $2,4$ 上有

$$
\omega t_0+Lb=\nu t_0+Mb=0,\qquad \omega b=\nu b=0 .
$$

乘 $\omega$ 得 $t_0=0$，再由联合条件得 $b=0$。辅助次数 $3$ 给出某 $u,v\in A$ 使

$$
\omega h+Lk=Fu,\qquad \nu h+Mk=Fv .
$$

统一把辅助变量写在左边。消去 $h$ 后，按 $\theta_r$ 的坐标有 $(M-\mu_rL)k_r=R_r(v-\mu_r u)$。每对应用 (2) 给 $v=\lambda u$，两个特征值不同迫使 $u=v=0$。最后 $U_\lambda$ 单射给 $k=0$，继而 $h=0$。极限联合单射给出一般非零 $t$ 的联合单射。此时 $j=6$ 且 $C_3$ 单射，开性判据适用。

## 从十三维到十五维

给十三维强块添两个旁观变量 $x,y$。仍取满足两个二次条件的 $L,M$，且令 $M:A\to K$ 也单射。以旧底层为相对零点。$L+xy$ 从相对次数 $1$ 到 $3$ 在 $J\oplus xA\oplus yA$ 上单射，$xyJ$ 分量首先检测 $J$。在相对次数 $2$ 到 $4$ 上的联合映射

$$
(L+xy,M): K\oplus xJ\oplus yJ\oplus xyA
\longrightarrow (xT\oplus yT\oplus xyK)^2
$$

也单射。一次辅助分量用旧联合条件，$xy$ 分量先由 $M$ 检测 $A$，再由 $L+xy$ 检测 $K$。两处 $j-3$ 均低于旧底层，故开性判据适用。取交即得 (1)。
