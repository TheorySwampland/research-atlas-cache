# 四元数作用的符号与二进格

本次推导。考虑稳定正定偶幺模格 $K$ 的四元数群
\[
 Q=\langle i,j\rangle,\qquad z=i^2=j^2=-1,\quad k=ij,\quad H=Q/\langle z\rangle .
\]
要求 $z$ 在格上为负号。写 $\operatorname{rank}K=4r=24n$，先假设 $n$ 偶，并给定一个实现这些格等距的群同态 $Q\to\operatorname{Aut} V_K$。把 $z$ 的二阶 orbifold 记为 $Y$。假设和结论中所谓规范提升是指下面 (2) 决定的三个位于 $\operatorname{Aut}Y$ 的对合，不是原来位于 $\operatorname{Aut}V_K$ 的四阶元。

**定理。** 记 $M=K/2K$，$s=\dim_{\mathbb F_2}M^H$。则 $s\ge r$，并有

* 若 $s=r$，三个规范提升的乘积在 $Y$ 的新添部分上为 $(-1)^{n/2}$，与最初给定的群同态无关。
* 若 $s>r$，通过改变格作用的同态提升，可以实现两种符号，特别可以使三个规范提升构成 $H$ 作用。

当乘积为正号时，按[两步扩张](quaternion-orbifold.md)可得强有理全纯的 $\mathcal Z$。由于所有非平凡扭模从临界分次以后开始，$\mathcal Z_n=(V_K^Q)_n$。若 $n\equiv2\bmod4$，则 $s=r$ 排除这种两步扩张。$s>r$ 时另见[超奇异格特征标](quaternion-theta.md)，它排除从此处得到奇数临界维数。

## 规范提升

任一四阶元 $\alpha$ 的平方为 $z$。按[负号扭模和四阶模变换](quaternion-orbifold.md#第一步扩张及规范符号)的同一推导，$z$ 扭模最低权为 $3n/2$，四阶扭模最低权为 $9n/8$，因 $n$ 偶两者型均为零。写 $x(\tau)=(\eta(\tau)/\eta(2\tau))^{24}$。以四阶元定义的迹列满足
\[
 F(0,1)=x(2\tau)^{n/2},\qquad
 F(2,1)=\frac{2^{6n}}{x(\tau+1/2)^{n/2}} .\tag{1}
\]
$Y=V_K^z\oplus V_K(z)_{\mathbb Z}$ 的第二项最低空间 $T$ 位于权 $3n/2$，维数 $2^{2r}$。用 $\alpha$ 的型零四阶标号，在 $Y$ 的偶、偶成分 $(a,b)$ 上以 $\mathrm e(b/4)$ 作用得到规范对合 $\bar\alpha$。由 (1) 的首项
\[
 \operatorname{Tr}_{T}\bar\alpha=\epsilon 2^r,\qquad
 \epsilon=(-1)^{n/2}.\tag{2}
\]
这次需要保留该符号。在 $Y$ 上另一提升与它只差量子对合，即在 $V_K(z)_{\mathbb Z}$ 上乘负号。两者的型分别为零和一。后者在四阶标号上按 $\mathrm e((2a+b)/4)$ 作用，故 $S$ 变换留下 $(1,1),(1,3),(3,1),(3,3)$ 的特征标之和，权模一为奇四分数。前者留下 $a$ 奇、$b$ 偶的四项，权均属半整数。这也说明若要在第二步取各扭模中的整权成分，三个规范选择都是必要的。

乘积 $\bar i\bar j$ 在 $V_K^z$ 上与 $\bar k$ 相同，故它是 $\bar k$ 或其乘以量子对合。由此也知 $\bar i,\bar j$ 交换，因为它们和其乘积都是对合。只需计算 (2) 所在空间上的相对符号。

## 扭模最低层

用环面共轭使 $z$ 是标准负号提升。$M$ 上有二次型 $q(v)=(v,v)/2\bmod2$ 和非退化极化 $b$。在标准[格负号扭模的有限群表示](https://arxiv.org/pdf/math/0210274#page=8)中取矩阵 $E_v$，$E_0=1$，满足
\[
 E_v E_w=\pm E_{v+w},\qquad
 E_v^2=(-1)^{q(v)},\qquad E_v E_w=(-1)^{b(v,w)}E_w E_v .
\]
非零 $v$ 的迹均为零，所以这 $2^{4r}$ 个矩阵是 $\operatorname{End}T$ 的基。$\bar\alpha$ 在 $T$ 上的限制记作 $U_\alpha$，共轭时把 $E_v$ 送到 $\pm E_{\alpha v}$。确切地说，原 $\alpha$ 可作用到唯一的全负号扭模上，差一个标量，在其整权部分上取规范标量就给出 $U_\alpha$。共轭式由负号扭顶点算子的格态首系数读出。一个格角色 $\lambda_a$，定义为在动量 $v$ 上乘 $(-1)^{b(a,\bar v)}$，则相应扭模上直接用 $E_a$ 实现，因为它对半整数振子平凡，对格态的交换子恰为该角色。

置
\[
 W_\alpha=\ker(1+\alpha:M\to M)=\operatorname{im}(1+\alpha:M\to M).
\]
等号成立，因为 $1+\alpha$ 的像含 $2K$，指数为 $2^{2r}$，而模二平方为零。因此两边维数都是 $2r$。又 $(x,\alpha x)=0$ 给出 $q((1+\alpha)x)=0$，所以 $W_\alpha$ 为全奇异的拉格朗日子空间。对 $v\in W_\alpha$ 共轭号必为正，否则 $U_\alpha$ 的迹为零，违背 (2)。从而 $U_\alpha$ 与每个 $E_v$ 交换，其矩阵展开支撑在 $W_\alpha^\perp=W_\alpha$。写成
\[
 U_\alpha=\epsilon 2^{-r}\sum_{v\in W_\alpha} d_\alpha(v) E_v,\qquad
 d_\alpha(0)=1,\qquad d_\alpha(v)\in\{\pm1\}.\tag{3}
\]
最后一条由 $U_\alpha E_x=\pm E_{\alpha x}U_\alpha$ 比较系数即得，它把零处系数传到 $(1+\alpha)x$ 处。无须同时把三套算子对角化。

## 两种符号

选 $i,k$ 比较，$W_i\cap W_k=M^H$。由 (3) 取迹，只有相同 $v$ 配对，且 $E_v^2=1$，故
\[
 \sum_{v\in M^H} d_i(v)d_k(v)=\operatorname{Tr}_T(U_i U_k)
          =\varepsilon\,\epsilon\,2^r ,\tag{4}
\]
其中 $\varepsilon=\pm1$ 是要求的乘积符号。由 (4) 必有 $s\ge r$。若 $s=r$，每项都等于同一个符号，而零处为正，所以 $\varepsilon=\epsilon$。

若 $s>r$，必有某个 $a\in M^H$ 满足 $d_i(a)d_k(a)=-1$。保持 $j,z$ 不动，把原格作用的 $i,k$ 分别换成 $\lambda_a i,\lambda_a k$。这是群同态，因为 $\lambda_a$ 是与原群作用交换的二阶角色。由 (2)、(3)，新的两个规范算子在 $T$ 上分别为
\[
 d_i(a) E_a U_i,\qquad d_k(a) E_a U_k .
\]
事实上它们各自实现正确的共轭，而 $\operatorname{Tr}(E_aU_i)=d_i(a)\epsilon 2^r$，对 $k$ 也一样。$E_a$ 与两个算子交换且平方为一，因此 (4) 的符号翻转，定理得证。

## 可以直接计算的格不变量

定义 $\mathcal N=1+i+j+k$。因 $M^H$ 是 $1+j$ 在 $W_i$ 上的核，
\[
 s=2r-\operatorname{rank}_{\mathbb F_2}(\mathcal N|M).
\]
特别地 $s=r$ 等价于 $M$ 是自由 $\mathbb F_2[H]$ 模。一个方向直接看正则块。反过来提升 $\mathcal N M$ 的 $r$ 个基向量，得到从 $r$ 份正则块到 $M$ 的映射。源的每个非零子模都含非零固定向量，而这些固定向量的空间被单射送入目标，故映射单射，再由维数即得同构。

对每个标准四元数轨道取一份 Lipschitz 格，合在一起形成 $4r$ 个正交单位坐标。对 $D_{4r}^\pm$ 的号约定为全半整数陪集代表的符号奇偶，偶为正。则 $D_8^+$ 是 Hurwitz 稳定格，$\mathcal N$ 模二为零；$D_8^-$ 模二为自由模。一般的局部分解见[二进格分类](quaternion-local.md)。因此 $s>r$ 恰是局部标准和中至少出现一份 $D_8^+$ 的条件。
