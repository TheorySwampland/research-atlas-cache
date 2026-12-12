# 真实物理谱与压力的双向秩比较

设 $N=n+r$，$n\ge2,\ 1\le r\le n$，固定 $m>0$ 和逆温紧区间 $I\Subset(0,\infty)$。$Z_j$ 是题卡在秩 $j$ 的原始配分函数。令 $p_j=j^{-2}\log Z_j$，$L=\log(eN)$。本节证明

$$
\boxed{\ \sup_{\beta\in I}|p_N-p_n|\le C_{m,I}\,(r^3/N)^{1/4}L^3 .\ }
\tag{1}
$$

因而对 $r=o(N^{1/3}/L^4)$ 有全整数秩的双向连续性。这里的连续性指两秩压力差趋零，不能令 $r$ 与 $n$ 同阶后断言仍有此结论。另有带明确缓冲的双向谱计数比较，见式 (10)。

[同秩消荷](same-rank.md)是唯一新的比较输入。本节把两方向的能量、熵和表示界写出，避免对旧稿的多步骤恢复估计产生依赖。降秩的角块思路可对照[旧尝试的单向软约束比较](../../20261027-gibbs-confinement/work/downward-soft-gauss-comparison.md)。

## 共同界

在秩 $j$ 记物理态为 $\rho_j$，取整个物理 Gibbs 态，或能量 $\le E$ 的物理谱子空间上的均匀态，$E\le E_*j^2$，子空间非零。写 $R^2=|X|^2$。两种态都满足

$$
\operatorname{Tr}\rho_j H_{j,m}^2\le Cj^4,\qquad
\langle T+V+m^2 W+|F|\rangle\le Cj^2,\qquad
\langle R^4\rangle\le Cj^2.
\tag{2}
$$

谱态的第一式由下界 $H_{j,m}\ge-C_m j^2$ 得到。热态由 $\log Z_j(\beta)\ge-Cj^2$ 和 $\log Z_j(\beta/2)\le Cj^2$ 知正尾 $\Pr(H\ge x)\le e^{C'j^2-\beta x/2}$，取与一的较小者积分即可。第二式由[谱带估计 (1)](spectral-band.md)和 Yukawa 线性界得到。第三式用同文加权本征函数恒等式取 $f=R$，有
$$
c_m j\langle R^4\rangle_\phi\le (E_\phi+C_m j^2)\langle R^2\rangle_\phi+1/(2j),\qquad
\langle R^2\rangle_\phi\le C_m(E_\phi+C_m' j^2)/j.
$$
用第一式平均即证。九种频率一玻色振子的总占据数期望至多 $Cj^2$，八种复费米子也如此。这里及下文可把常数取在正质量紧区间上一致。

把秩 $N$ 的无迹色空间分为左上角无迹部分 $A$ 和正交补 $B$，后者实维 $l=N^2-n^2\le2Nr$。写 $X=A+B$ 并令 $P$ 是秩 $n$ 的首坐标投影，$Q=1-P$。实振子和复费米 Fock 空间按该正交和分解，选 $A$ 在前的 CAR 排序。所有纯 $A$ 的偶次算符按通常张量积作用。用 $\mathsf b_j$ 表示秩 $j$ 的半最高权一范数算符。

## 降秩

令 $\tau$ 为 $\rho_N$ 的 $A$ 边缘态，角坐标按原值认同于秩 $n$。$SU(N)$ 的伴随表示不可约，故任一玻色或复费米种类的一体密度在色空间为标量。对 $B$ 的总占据数 $\mathcal N_B$（玻色用秩 $N$、频率一归一化）及位置有
$$
\langle\mathcal N_B\rangle\le C l,\qquad
\langle|B|^2\rangle\le C r .
$$
与独立振子热态及费米最大混态比较，$S(\rho_B)\le C l$。物理支撑在 $\operatorname{diag}(U(n),I_r)$ 的共轭作用下不变且逐向量固定，因任一 $U(N)$ 共轭等同于某个 $SU(N)$ 共轭。$B$ 的每个跨块产生算符按基本表示或其对偶变换，其余模式平凡。因此 $B$ 侧总次数 $k$ 的全部权的一范数至多 $k$。一个 $A$ 侧不可约表示只能与其对偶在 $B$ 侧配成 singlet。按两侧表示及 $B$ 占据数联合分解，得
$$
S(\tau)\ge S(\rho_N)-C Nr,\qquad
\operatorname{Tr}\tau\mathsf b_n\le \tfrac12\langle\mathcal N_B\rangle\le C Nr .
\tag{3}
$$

比较能量。动能因系数 $1/n$ 增大而至多增加 $C Nr$，质量项只减。四次项可直接控制中间投影。因位置边缘共轭不变，可先固定 $X$，把 $P$ 当作 Haar 均匀的秩 $n$ 投影。令 $P_0=P-(n/N)I$。无迹空间的伴随不可约性和 $\operatorname{Tr}P_0^2=nr/N$ 给出
$$
\mathbb E(P_0 M P_0)=\frac{nr}{N(N^2-1)}(\operatorname{Tr}(M)I-M/N).
$$
具体地，在无迹实正交基中各分量具有共同的方差 $nr/[N(N^2-1)]$ 且不相关，再用完备关系。置 $D=X_iP_0 X_j-X_jP_0X_i$，则
$$
\begin{aligned}
\mathbb E\|[A_i,A_j]\|_{\rm HS}^2
&=\mathbb E\|P((n/N)[X_i,X_j]+D)P\|_{\rm HS}^2\\
&\le (n/N)^2\|[X_i,X_j]\|_{\rm HS}^2+\mathbb E\|D\|_{\rm HS}^2,\\
\mathbb E\|D\|_{\rm HS}^2&\le\frac{4r}{N^2-1}\operatorname{Tr}(X_i^2)\operatorname{Tr}(X_j^2).
\end{aligned}
$$
先删掉最外两个投影，交叉项因 $\mathbb E P_0=0$ 精确消失。由 (2) 求和得到 $\langle V_n(A)\rangle\le\langle V_N(X)\rangle+C Nr$。

Yukawa 项关于坐标的一次系数按伴随表示变换，故由物理态的共轭不变性，$\langle F_N(B)\rangle=l\langle F_N(X)\rangle/(N^2-1)$，绝对值至多 $C Nr$。$F_N(A)$ 的一粒子伴随算符分块保持 $\mathfrak{su}(n)$ 与 $B$，在前者恰为原 $F_n(A)$ 的系数，在后者的伴随作用 HS 范数平方为 $2r|A|^2$（从 $2N|A|^2$ 减去 $2n|A|^2$）。由[费米矩阵的迹范数估计](spectral-band.md)得剩余项范数至多 $C\sqrt{lr}|A|$，均值至多 $CNr$。综合得到
$$
\operatorname{Tr}\tau H_{n,m}^{\rm amb}\le\operatorname{Tr}\rho_N H_{N,m}
+C Nr.
\tag{4}
$$

## 升秩

在 $\rho_n$ 后添 $B$ 的频率一、振子质量参数 $n$ 的独立玻色真空，及全 $B$ 复费米真空，得环境态 $\sigma$。保持 $A$ 的全部相关，$S(\sigma)=S(\rho_n)$。$A$ 中动能系数只减，势能及质量项系数仅增 $r/n$ 的相对量。$B$ 的二次能至多 $C l$。Yukawa 有 $B$ 坐标的线性项均值为零，$F_N(A)$ 中纯 $B$ 费米真空收缩正比于色指标的 $\delta$，与反对称结构常数相乘为零。

四次势按不同空间方向展开。纯 $A$ 与 $[B_i,B_j]$ 的交叉期望因独立中心化而为零，其他含奇数 $B$ 坐标的项同样为零。对混合平方及纯 $B$ 平方，频率一真空方差 $1/(2n)$ 给
$$
\begin{aligned}
\mathbb E_B\|[A_i,B_j]\|_{\rm HS}^2
&=\frac{2r}{2n}\operatorname{Tr} A_i^2,\\
\mathbb E_B\|[B_i,B_j]\|_{\rm HS}^2
&\le \frac{2Nl}{4n^2}\qquad(i\ne j).
\end{aligned}
$$
第一式仍由两个伴随迹之差，第二式把第二个色基求和扩大到全体。故
$$
\operatorname{Tr}\sigma H_{N,m}^{\rm amb}
\le \operatorname{Tr}\rho_n H_{n,m}+C Nr .
\tag{5}
$$

为估计电荷，取所有玻色模式共同的振子质量参数 $n$ 与频率一，故色旋转的生成元正是单粒子共轭作用的二次量子化，费米生成元亦然。块对角生成元湮灭原 $\rho_n$ 支撑与附加真空的乘积。非对角生成元把一个 $A$ 粒子移至 $B$，其余含 $B$ 湮灭算符的项在此态上为零。对所有生成元的作用范数平方求和，$B$ 真空收缩给不同种类与输出颜色的正交。每一输入 $A$ 颜色所受单粒子总平方就是 $2rI_A$，因全伴随 Casimir 为 $2N$，块对角贡献为 $2n$。写 $\mathcal N_A$ 为总占据数，有
$$
\operatorname{Tr}\sigma\mathcal C_N=2r\operatorname{Tr}\rho_n\mathcal N_A\le C r n^2,\qquad
\operatorname{Tr}\sigma\mathsf b_N\le C Nr ,
\tag{6}
$$
第二式用 $\mathcal C_N\ge N\mathsf b_N$。在有限粒子子空间上逐次算得该等式，再按总粒子数正交分解延拓。$\sigma$ 只用来做环境态比较，未把其支撑误认为物理 singlet。

## 热迹推论

两方向均对输出应用[同秩估计 (3)](same-rank.md)，对输入取 Gibbs 态。若 $1\le r\le N^{1/3}$，则
$$
|\log Z_N-\log Z_n|
\le C\big(Nr+ N L^3(Nr)^{3/4}\big)
\le C'N^{7/4}r^{3/4}L^3 .
\tag{7}
$$
两秩热压有共同绝对界，故改变归一化的 $O(r/N)$ 被吸收。更大的 $r$ 用该绝对界即可。这证明 (1)，包括此前两种不同增秩、降秩缓冲不能直接拼合时的邻秩比较。

## 谱计数推论

固定 $E_*>0$，记 $\mathscr N_j(E)$ 为原物理累计计数，令 $\delta=(r^3/N)^{1/4}L^3$，假设 $\delta\le1$。以下 $i,j$ 取 $(n,N)$ 或 $(N,n)$。对任意固定 $D_0$，取 $K$ 足够大并记
$$
\widetilde H_j=H_{j,m}^{\rm amb}+K j\log^3(ej)\mathsf b_j^{3/4}.
$$
对 $x\le D_0N^2$，由环境下界，$\widetilde H_j$ 在该窗口可能出现的 $b$ 均满足 $b^{3/4}\log^3(ej)\le C_{D_0,m}j/K$。因 $N\le 2j$，应用[同秩估计 (1)](same-rank.md)时可把其中 $E_*$ 取到 $4D_0$。选 $K$ 支付能量偏移并使所有相关 $b$ 落在适用范围，得
$$
\widetilde{\mathscr N}_j(x)\le e^{C N^{3/2}}\mathscr N_j(x).
\tag{8}
$$
这里 $\log$ 维数损失至多 $C\sqrt j\, b^{3/4}\log^3(ej)\le C' N^{3/2}$，不同表示数的对数也在此内。对 $b=0$ 直接用原计数。需注意 $K$ 依赖 $D_0$，故先定 $D_0=E_*+1$（可取 $E_*$ 放大使其为正），再定 $K$。

若 $E\le E_*i^2$，令 $\rho_i$ 为秩 $i$ 的物理均匀谱态，$M=\mathscr N_i(E)>0$。由 (2)–(6)，相应的环境输出 $\omega$（$\sigma$ 或 $\tau$）满足
$$
\operatorname{Tr}\omega\widetilde H_j\le E+C_1 N^2\delta .
$$
取 $x=E+(C_1+1)N^2\delta$。当 $\delta\le1/(C_1+1)$，即有 $x\le D_0N^2$。设 $\mathsf P=\mathbf1_{(-\infty,x]}(\widetilde H_j)$，则从 $\widetilde H_j\ge-C_mN^2$ 和上式得 $\operatorname{Tr}\omega\mathsf P\ge c\delta$。在升秩时 $\omega\le I/M$。在降秩时先在 $B$ 侧保留占据数 $\le C_2Nr/\delta$ 的投影，再取边缘态得到未归一化的 $\omega'$。遗失的部分是正算符且迹由 (3) 前的占据数估计控制在 $c\delta/2$ 以下。有限 $B$ 侧的维数至多
$$
D_B=2^{8l}\binom{9l+\lfloor C_2Nr/\delta\rfloor}{9l}
\le \exp(C_3 Nr\log(eN)),
$$
因 $\delta^{-1}\le N^{1/4}$。原谱态 $\le I/M$，故 $\omega'\le D_B I/M$。两方向于是都有
$$
c\delta/2\le (D_B/M)\,\widetilde{\mathscr N}_j(x).
\tag{9}
$$
这里无需 $B$ 截断与原哈密顿量对易。合并 (8)、(9)，且 $r\le N^{1/3}$，得
$$
\boxed{\quad
\mathscr N_i(E)\le e^{C N^{3/2}}
\mathscr N_j(E+C N^2\delta),\qquad
(i,j)=(N,n),(n,N).
\quad}
\tag{10}
$$
式 (10) 的条件为 $E\le E_*i^2,\ \delta\le\delta_0=(C_1+1)^{-1}$，$M=0$ 时平凡成立。

尤其在 $\delta\to0$ 的范围两秩基态密度之差为 $O(\delta)$，累计计数密度在相差 $O(\delta)$ 的阈值上双向比较，对数密度误差 $O(N^{-1/2})$。选 $E_*$ 大于固定高斯试探值即可用于基态。该阈值缓冲未在谱跳点处直接去掉。
