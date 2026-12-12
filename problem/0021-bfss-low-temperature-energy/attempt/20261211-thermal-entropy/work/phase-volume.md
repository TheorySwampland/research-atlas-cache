# 不变相位扰动后的谱隙

采用[不变动量相位](invariant-phase.md)及其符号，$E=\ker B$，$P=E^\perp=\operatorname{ran}B$，下文也用同一字母表示正交投影。$Y$ 为末六个完整 Hermitian 矩阵的实位置。$g(X,Y)$ 按[局部扰动式 (2)](defect-noise.md)定义，即前三和后六分别作竖排有界化，再将两组的共轭平均等权合成。对输入能量 $O(n^2)$ 的环境态，输出 $\sigma$ 满足
$$
 \Pr_\sigma\{g(X,Y)<t^2/L^6\}=o(1),\quad
 t=n^{-82a},\quad L=\log(en),\quad K=\lceil n^{1-a}\rceil.
\tag{1}
$$
证明的要点是把小球的 Fourier 变量限制在约束的实对偶空间上，极分解中的自由度只在 $O(k)$ 行取网。整个 $P$ 上的酉网可能代价过高。

## 条件化和线性约束

由[不变相位代价定理](invariant-phase.md)，输出可先要求 $|Y|\le L\sqrt n$，失概率 $O(L^{-2})$。前三个位置的分布完全不变，故可要求[大维数切口 (2)](defect-detector.md)成立。因而在活动区，$\dim P\le CK$，且 $A$ 等于一的空间余维为 $O(K)$。本节中凡用 $A,B$ 均指[大子空间标架](bulk-frame.md)及[检测矩阵](defect-detector.md)中的正收缩。

固定 $X$，再条件于六个 $E Y_i E$，记该组为 $Y_0$。这个先后次序合法，因为相位只依赖 $p_i$ 中 $E p_i E$ 之外的分量。确实 $B E=0$。对每个 $X$ 在正交直和的坐标系中做部分 Fourier 变换即可。不需对 $E(X)$ 微分。可由有限维谱投影和可测 Gram–Schmidt 选基。余下实坐标的动量记 $p$，在相位公式中将其 $E p_i E$ 项填零。

只需处理 $|Y_0|\le L\sqrt n$。取
$$
 G=E\ \cap\ \ker(A-I)\ \cap\
       \mathbf1_{[0,L^4]}\left(\sum_i (E Y_i E)^2\right)\mathbb C^n .
$$
记 $g_0=\dim G=n-o(n)$，有 $\|P_G Y_i E\|\le L^2$。$G$ 在条件化后已固定。因 $A P_G=P_G$、$P_GB=0$，此处没有假设 $A B=0$。

若坏事件发生，[原小球证明的弱向量段](defect-noise.md)只用了输出矩阵的两个小能量和起点的前三个坐标，故给出
$$
 1\le k\le4K,\quad s=\lfloor1.01k\rfloor,\quad V,V_s,\quad
 \#\{\sigma_j(BV)\ge1/10\}\ge0.37k .
$$
$V,V_s$ 分别为前 $k,s$ 个向量的标架。令
$$
 D_Y=(I+\sum_i Y_i^2)^{-1/2},\quad F_j=Y_j D_Y,\quad
 D_Y Y_i V=V_s A_i +H_i,\qquad A_i=V_s^*D_Y Y_i V .
$$
则 $\|A_i\|\le1$、$\|H_i\|_2\le C\sqrt k\, t L^{-5/2}$。$\|\cdot\|$ 为算符范数。此处不能直接断言 $P_GD_Y^{-1}$ 有界，因为跨块 $P_GY_jP$ 尚未固定。改用恒等式
$$
 D_Y^{-1}=D_Y+\sum_j Y_j F_j .
$$
置 $U_{ji}=P F_j H_i$、$W=P_G D_Y^{-1} V_s$、$V_P=P V,\ V_E=E V$。左乘上式作分解，得到六个约束
$$
 \sum_{j=1}^6 P_G Y_j P M_{ji}
   = W A_i-P_G Y_i E V_E +D_i',
 \quad M_{ji}=\delta_{ji}V_P-U_{ji},\quad
 \|D_i'\|_2\le C\sqrt k\, t L^{-1/2}.
\tag{2}
$$
其中 $D_i'=P_G D_Y H_i+\sum_j P_G Y_j E F_j H_i$，只用了条件化块的界。$W$ 的算符范数至多 $1+|Y|$。把 $M_{ji}$ 排成从 $(\mathbb C^k)^6$ 到 $P^6$ 的矩形矩阵 $M$，有 $\|M\|\le C$，且
$$
 \| (I_6\otimes B) M-I_6\otimes(B V_P)\|_2
 \le C\sqrt k\,t L^{-5/2}.
$$
由奇异值的 HS 扰动不等式，或在误差算符的 $>1/20$ 右奇异空间的正交补上限制，$(I_6\otimes B)M$ 至少有 $2.20k$ 个奇异值不小于 $1/20$，因为 $6\cdot0.37=2.22$。

对 $M$、各 $A_i$ 用算符范数 $n^{-5}$ 网，可在上述集合内取网。对数基数为 $O(K k\log n)=o(nk)$。在 $|Y|\le L\sqrt n$ 上，所有替换误差均吸收到 (2) 的误差中。下文沿用 $M,A_i$ 表示网点，保留奇异值条件。把 $W,V_E$ 当成任意复矩阵，它们在 (2) 右侧扫出的复线性子空间 $\mathscr D$ 维数至多 $g_0 s+nk$，只依赖固定的 $X,Y_0$ 及网点。

## 固定网点的 Fourier 变量

将六个左端矩阵横排在 $\mathbb C^{g_0\times 6k}$。取
$\mathscr S$ 为 $\mathscr D^\perp$ 与每行的共轭转置都在 $(I_6\otimes B)M$ 的好右奇异空间内的矩阵空间之交。于是
$$
 \dim_{\mathbb C}\mathscr S\ge 2.20 g_0 k-g_0 s-nk\ge 0.1nk .
$$
对未条件化坐标定义实线性映射
$$
 \mathcal T(Y)=\operatorname{pr}_{\mathscr S}
             [P_G Y_1P,\ldots,P_G Y_6P]\,M ,
$$
此式中的投影施于**乘完 $M$ 的整个横排矩阵**。坏事件要求 $\|\mathcal T(Y)\|_2\le C\sqrt k\,t/\sqrt L$。令 $\mathscr S$ 的实维为 $D_*=2\dim_{\mathbb C}\mathscr S$。用实 HS 配对，对于 $z\in\mathscr S$，$\mathcal T^* z$ 的六个 $P\leftarrow G$ 方块是 $M z^*/2$ 的六个行块，反向块取其伴随，其余为零。于是
$$
 V(\mathcal T^* z)=
 [B(\mathcal T^*z)_1 A,\ldots,B(\mathcal T^*z)_6 A],
 \qquad
 \|V(\mathcal T^*z)\|_2\ge \tfrac1{40}\|z\|_2 .
\tag{3}
$$
在这里使用 $A P_G=P_G$，而 $B$ 消去反向块。六个行块的左像都在固定空间 $P_0=\sum_{j,i}\operatorname{ran}(BM_{ji})\subset P$，维数至多 $36k$。

## 极分解与子水平集体积

取一给定 $|p|\le n^4$。若
$$
 \|\mathcal M(X,p+\mathcal T^*z)-\mathcal M(X,p)\|\le u ,
$$
由[大子空间标架 (5)](bulk-frame.md)，
$$
 \|H_\varepsilon(V')-H_\varepsilon(V)\|_2\le C u,\qquad
 V'=V(p+\mathcal T^*z),\quad V=V(p).
$$
这里 $V$ 局部记号与前面的特征标架无关。确实 $V=V(I_6\otimes P_A)$，且 $f_\varepsilon(0)=0$，差的每个方块都以 $P_A$ 为左右支撑。又
$$
 \||V'|-H_\varepsilon(V')\|_{\rm op}\le\varepsilon,\qquad
 |V'|=(V'^* V')^{1/2},
$$
$V$ 同理。给两个矩形矩阵补零行成 $6n$ 阶方阵。取酉极分解 $V'=U'|V'|,\ V=U|V|$，故 $V'-U'U^* V=U'(|V'|-|V|)$。投影到前 $n$ 行中的 $P_0$，有一个从 $P$ 到 $P_0$ 的收缩 $C_*$，满足
$$
 \|P_0 V' - C_* V\|_2\le C(u+\varepsilon\sqrt k).
\tag{4}
$$
平滑误差用了左投影秩而非整个矩形宽度。对这组收缩取算符范数 $n^{-5}$ 网，基数至多 $\exp(C Kk\log n)$，因 $|p|\le n^4$，增加误差至多 $n^{-1}$。由 (3) 和左像性质，对固定网点，(4) 所容许的 $z$ 集合直径至多 $C'(u+\varepsilon\sqrt k)$。因而子水平集的 $D_*$ 维 Lebesgue 体积至多
$$
 e^{C K k\log n}\operatorname{vol}_{D_*}(B_{C'(u+\varepsilon\sqrt k)}).
\tag{5}
$$
这一步只取 $O(Kk)$ 个复参数的网，不为整个极分解付 $K^2$ 个参数。

## 反演

固定 $X,Y_0$ 后的条件输入可看作任意向量值动量波函数 $\psi(p)$。混态先纯化。对所有网点共同作一次 $|p|\le n^4$ 的截断。按输入的 $O(n^3)$ 动量二阶矩，截断的总 $L^2$ 误差平方在对 $X,Y_0$ 积分后至多 $C n^{-5}$。此后对每个 $Z$ 的酉及位置事件投影都不放大该误差。以下把截断后的波函数仍记作 $\psi$，不重新归一化。

对相位平均后的 $\mathcal T(Y)$ 分布取特征函数。频率 $z$ 对应动量平移 $\mathcal T^*z$。由 (2) 的实标准高斯特征函数（指[相位定义](invariant-phase.md)）及 Cauchy–Schwarz，该特征函数绝对值至多
$$
 \int \|\psi(p)\|\|\psi(p+\mathcal T^*z)\|
  \exp\left[-\frac{t^2}{2n}
 \|\mathcal M(X,p+\mathcal T^*z)-\mathcal M(X,p)\|^2\right]\,dp .
$$
先对 $z$ 积分，使用 $2ab\le a^2+b^2$ 和 $(p,z)\mapsto(p+\mathcal T^*z,-z)$，上界变成 $\|\psi\|^2$ 乘指数核在 $|p|\le n^4$ 上的 $z$ 积分上确界。按 (5) 作层积分，令 $\lambda=t^2/(2n)$，得到
$$
 e^{C K k\log n}\operatorname{vol}_{D_*}(B_1)\,C^{D_*}
 \int_0^\infty 2\lambda u e^{-\lambda u^2}(u+\varepsilon\sqrt k)^{D_*}\,du
 \le e^{C K k\log n}(C'\sqrt n/t)^{D_*}.
$$
右侧用了 $(u+v)^D\le2^D(u^D+v^D)$、$\operatorname{vol}_{D}(B_1)=\pi^{D/2}/\Gamma(1+D/2)$，以及 $\varepsilon\sqrt k/\sqrt{D_*}\le C\sqrt n/t$。Fourier 反演给出有界密度，乘以半径 $C\sqrt k\,t/\sqrt L$ 的球体积，得条件坏质量至多
$$
 \|\psi\|^2 e^{C K k\log n}(C'/\sqrt L)^{D_*}.
$$
连同第一次取网的基数，对 $k$ 求和趋零，且相对 $\|\psi\|^2$ 一致。积分回全部条件变量，最后恢复动量截断、位置球及前三个矩阵的好集，证得 (1)。这里没有把量子相位解释成对位置的独立经典平移。
