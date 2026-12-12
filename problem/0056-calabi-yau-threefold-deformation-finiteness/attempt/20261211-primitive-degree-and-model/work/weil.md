# 奇异终点上 Weil 素除子的混合次数

本节处理 [收缩终点](core.md) 的 Cartier 格未必包含全部 Weil 类的问题。只讨论实际 crepant 双有理态射 $\pi:X\to Z$，其中 $X$ 是题定光滑三维簇，$Z$ 是正规射影 Gorenstein canonical 三维簇。所有拉回和交数均用实际 Cartier 类，非 Cartier 的素除子另取严格变换。以下为纸面推导。

## 结论

记 $V=N^1(Z)_{\mathbf R}$、$F(D)=D^3$，并把 $V$ 视为 $X$ 上的拉回子空间。对任一 $Z$ 上的 Weil 素除子 $P$，记其在 $X$ 上的严格变换为 $P_X$，定义

$$
 f_P(D)=D^2 P_X,\qquad l_Z(D)=\min_P f_P(D)
$$

（最小值用于 ample 整类）。第一式也可在 $Z$ 上把两个 Cartier 除子与循环 $[P]$ 相交。设 $B$ 是 $Z$ 的非零 nef 类，满足

$$
 B^3=0,\quad B^2 A>0\ \text{对一个 ample 类 }A,\qquad
 B\gamma>0\ \text{对每条整曲线 }\gamma\subset Z .             \tag{1}
$$

**定理 1。** 若 $f_P(B)=0$，则 $P$ 必为 $\mathbf Q$-Cartier。这一结论不假定 $P$ 或 $P_X$ 正规。

**定理 2。** 在 [有理 Lorentz 情形](lorentz.md) $F=LQ$ 下，设 $Q$ 各向异性且 ample 锥为其未来正分支，$L$ 在非零闭锥上正。存在 ample 整类 $D_i$，满足

$$
 D_i^3\longrightarrow\infty,\qquad l_Z(D_i)\ge \eta D_i^3
$$

其中 $\eta>0$ 可以依赖此终点。若 $c\ne0$ 则 $c(D_i)\asymp D_i^3$。定理也适用于满足相同条件的二元可约三次型。下面另外讨论二元不可约三次型的区别。

## 一、零交数与曲面伴随

设 $f_P(B)=0$。先在光滑 $X$ 上证明

$$
 BP_X^2=0,\qquad BP_XU=\lambda B^2 U
       \quad\text{对每个 }U\in N^1(X)_{\mathbf R}.            \tag{2}
$$

型 $\beta(U,V)=BUV$ 由 ample Hodge 指标取极限，正指数至多为一。$B$ 是其非根的零向量，因为 $\beta(B,A)>0$。故 $B^{\perp_\beta}$ 上的限制为负半定。特别是 $BP_X^2\le0$，一旦等号成立，$P_X$ 在 $B^{\perp_\beta}$ 上正交于整个子空间，给出 (2) 的第二式。

为得反向不等式，取正规化 $\nu:N\to P_X$、光滑射影解消 $\mu:S\to N$，记 $g:S\to Z$ 为复合，$D=g^*B$。整曲面 $P_X$ 是光滑簇上的 Cartier 除子，故为 Gorenstein，$\omega_{P_X}=\mathcal O_{P_X}(P_X)$。由有限态射对偶，

$$
 \nu_*\omega_N=\mathcal H om_{P_X}(\nu_*\mathcal O_N,\omega_{P_X})
       =\mathfrak c\otimes\omega_{P_X},
$$

这里 $\mathfrak c=\mathcal H om_{P_X}(\nu_*\mathcal O_N,\mathcal O_{P_X})$ 通过在共同函数域内乘法识别为导子理想。其在 $N$ 上的余维一消失阶给出有效 Weil 除子 $\Delta$，所以 $K_N+\Delta$ 是 $\nu^*K_{P_X}$ 的 Cartier 类。只在 $N$ 的光滑余维一开集取拉回，再在 $S$ 上闭包，得

$$
 K_S\sim(\nu\mu)^*K_{P_X}-\widetilde\Delta+G ,
$$

其中 $G$ 为 $\mu$-例外除子，没有符号要求。并未单独拉回 $K_N$ 或 $\Delta$。因 $D$ 对所有 $\mu$-例外曲线取零，

$$
 K_SD=BP_X^2-D\widetilde\Delta\le BP_X^2 .                   \tag{3}
$$

下证 $K_S D\ge0$。$D$ nef，$D^2=0$，且恰在 $g$ 收缩的曲线上为零。先在 $S$ 上逐次收缩 $g$ 收缩的光滑有理 $(-1)$ 曲线，抵达相对极小的光滑曲面。每步 $g$ 通过收缩分解，$D$ 为新曲面相应类的拉回，$K_SD$ 不变。分解也可由取像图的有限双有理性与新曲面的正规性得到。此时每条被 $g$ 收缩的整曲线 $R$ 满足 $R^2<0$，因它与 $g^*A$ 正交且 $(g^*A)^2>0$。若 $K_SR<0$，则由伴随和 $p_a(R)\ge0$ 推出 $K_SR=R^2=-1$ 且 $p_a(R)=0$，违反相对极小性。

若 $K_SD<0$，对很小的正有理 $\delta$ 和 ample 整类 $J$ 仍有 $(K_S+\delta J)D<0$。把 $D$ 视为曲线数值类，它是 nef 因而在闭有效曲线锥内。由[曲面锥定理，Fujino Theorem 3.2](https://arxiv.org/pdf/1001.3902#page=9)，可分解为一个 $K_S+\delta J$ 非负的闭锥元素与有限条 $K_S$ 负极射线的非负组合，至少一条系数为正。用 nef 的 $D$ 相交，因 $D^2=0$，每条参与的曲线均为 $D$ 零曲线，与上段矛盾。于是 (3) 与 Hodge 指标给出 (2)。

## 二、曲线中心上的下降

若 $E$ 是 $\pi$ 的例外素除子，则 $B^2E=0$，由 (2) 有 $BP_X E=0$。若 $E$ 映到曲线 $\Gamma$，投影公式给

$$
 0=(B\Gamma)\deg\big(\mathcal O_X(P_X)|_{E_{\eta_\Gamma}}\big).
$$

这里 $B\Gamma>0$。$E$ 整，特征零下其几何泛纤维约化，全部几何不可约分支共轭，因而 $P_X$ 在每一分支上次数均为零。去掉 $\Gamma$ 上有限个点后仍成立，可先有限扩域分开几何分支，取闭包并用平坦性和几何整性的开性。三维双有理态射中，支配曲线中心的一维纤维分支必扫出这样的例外素除子。故去掉 $Z$ 中有限个点后得到开集 $Z^0$，其上 $P_X$ 相对数值平凡。

在 $Z^0$ 上应用[相对无基点定理，Kawamata Theorem 2.1.1](https://chenjiangfudan.github.io/home/pdf/kawamata_book_2024.4.pdf#page=96)。$X$ 光滑、$K_X\sim0$，$P_X$ 相对 nef，且在双有理态射下自动相对 big。于是某正倍数相对自由。该系统收缩每条纤维曲线，因纤维连通而经 $Z^0$ 分解，给出 Cartier 下降。这里可全程用相对 Proj，或取像的 Stein 分解，再由 $Z^0$ 正规性识别有限双有理态射。把下降等价推到 $Z^0$，便有

$$
 P|_{Z^0}\ \text{为 }\mathbf Q\text{-Cartier},\qquad
 P_X|_{\pi^{-1}(Z^0)}=\pi^*(P|_{Z^0})
      \quad\text{作为有理除子}.                                \tag{4}
$$

最后的等式可从线性等价恢复，因为两侧之差若为主除子，推到正规底为零，原有理函数即从底上的单位拉回。

## 三、两个方向的小模型与体积符号

对两个符号分别取小射影双有理态射 $Y_\pm\to Z$，使 $\pm P$ 的严格变换 $P_\pm$ 为相对 ample 的 $\mathbf Q$-Cartier 除子。可参照 [Boucksom–de Fernex–Favre, Proposition 2.14 的证明](https://arxiv.org/pdf/1011.2847#page=18)。具体地，先由 [BCHM](https://arxiv.org/abs/math/0610203) 取小 $\mathbf Q$-factorialization，在其上将严格变换加一个从底拉回的充分正的 Cartier 类使之有效，再取小正系数形成 klt 对。因小态射是 crepant，相对对数典范模型给所需符号的相对 ample 模型。双有理态射下边界及伴随均相对 big，原模型没有相对例外除子，之后的收缩和取 ample 模型也不可能出现映到底上余维至少二的除子。也可在 $\pm P$ 的相对 nef 小模型上用相对无基点定理。由于 (4)，$Y_\pm$ 在 $Z^0$ 上都是同构。

取支配 $X,Y_+,Y_-$ 的共同光滑射影解消 $W$，到 $Z$ 的复合记为 $w$。把 $P_\pm$ 拉回 $W$ 后记为 $U_\pm$。由 (4)，$U_\pm$ 与 $\pm P_X$ 在 $W$ 上的拉回之差仅支撑在有限点的逆像上。故

$$
 B^2U_\pm=BU_\pm^2=0 .
$$

以下 $B,A$ 仍表示来自 $Z$ 的类。在 $W$ 上取固定很 ample 光滑曲面 $T$，$B|_T$ nef-big。其零曲线均为 $w$ 收缩的曲线。由于 $U_\pm$ 相对 nef，对充分小的 $t>0$，$(B+tU_\pm)|_T$ 仍 nef-big。确实，用 [core.md 的 Kodaira 分解](core.md#外侧消没)，只需检查有限条素曲线，原零曲线上的交数不会变负。若再减去充分小的 $\epsilon A$ 并在 $V$ 的方向稍作扰动，也保持此性质，因为 $V$ 在所有被收缩的曲线上都取零。

若某 $U=U_\pm$ 有 $U^3>0$，则 $(B+tU)^3=t^3U^3>0$。取很小的正有理 $t,\epsilon$，再将 $B-\epsilon A$ 在 $V$ 内充分精确地改为有理类，所得有理除子 $J$ 满足

$$
 J^3>0,\qquad B^2J<0,\qquad J|_T\text{ 为 nef-big}.
$$

对清分母的充分大整数 $m$，沿 $T$ 降阶消没有 $H^1(W,-mJ)=0$。由对偶 $H^2(W,K_W+mJ)=0$，而 $\chi(W,K_W+mJ)=m^3J^3/6+O(m^2)>0$。故 $K_W+mJ$ 有效。这与 $B^2(K_W+mJ)<0$ 矛盾。这里使用的是伴随类，未假定 $K_W$ 平凡。因而

$$
 P_+^3\le0,\qquad P_-^3\le0.                                \tag{5}
$$

## 四、共同图的混合交数

令 $G$ 为 $Y_+\times_ZY_-$ 中主分支的正规化，记 $P_\pm$ 的拉回为 $U,V'$。$M=U+V'$ 在 $G\to Z$ 上相对 ample，因为它来自两个相对 ample 除子的外和及有限态射。两个符号的推前相消，$M$ 为例外有理 Cartier 除子。由负性引理，$M\le0$。

若 $G\to Z$ 不是同构，则必有非零的 $M$。否则其相对 ample 性排除正维纤维，有限双有理到正规簇必为同构。每个 $-M$ 的素分支 $E$ 都映到 $Z\setminus Z^0$ 的一点。两个小模型在此点之上的纤维维数至多一，因而 $U^2 E=(V')^2 E=0$。相对 ample 性给

$$
 2UV'E=M^2E>0.
$$

于是

$$
 P_+^3+P_-^3=M\big(U^2-UV'+(V')^2\big)=-MUV'>0 ,
$$

与 (5) 矛盾。故 $G\to Z$ 为同构，两个小模型也均为同构，$P$ 为 $\mathbf Q$-Cartier，定理 1 得证。

## 五、二次域格点与统一下界

在定理 2 的情形，对任意非零未来零向量 $B$，(1) 由 [Lorentz 自对偶与各向异性](lorentz.md#有理对偶与格点轨道) 成立。若 $f_P(B)=0$，由定理 1，$P$ 为 $\mathbf Q$-Cartier。对每个未来零向量 $N$ 有

$$
 0\le N^2P=\frac23L(N)(N,P).
$$

这里 $(\, ,\,)$ 为 $Q$ 的极化。由自对偶及各向异性，$P$ 是 ample，故 $B^2P>0$，矛盾。因此 $f_P(B)>0$ 对每一素除子都成立。

取格中正交向量 $u,v$，$u$ ample，$Q(u)=a>0$，$Q(v)=-b<0$。写

$$
 B=\tfrac12(u+\sqrt{a/b}\,v),\qquad
 B'=\tfrac12(u-\sqrt{a/b}\,v).
$$

二者为不同的未来零向量，$A=B+B'=u$。取 [Pell 等距变换](lorentz.md#有理对偶与格点轨道) 的格保持正幂，膨胀因子为 $\lambda>1$。令

$$
 T_i=\lambda^i,\qquad D_i=T_iB+T_i^{-1}B'.
$$

则 $D_i$ 是 ample 整类，$Q(D_i)=a$，$D_i^3=aL(D_i)\asymp T_i$。

固定一般光滑曲面 $S\in|k\pi^*A|$，$k$ 充分大。它可由自由 big 系统的 Bertini 和连通性取得。由 $B|_S$ nef-big 及零曲线条件，同前有 $(B-\delta A)|_S$ nef，$\delta>0$ 固定。故对每个 $P$ 都有

$$
 ABP\ge\delta A^2P .
$$

确实，$P_X\ne S$ 时限制为有效，$P_X=S$ 时限制类本身自由。写 $h_P=A^2P\in\mathbf Z_{>0}$。$B^2P$ 和 $(B')^2P$ 同为正数且在固定实二次域中共轭。存在与 $P$ 无关的正整数 $e$ 使 $eB^2P$ 为代数整数，因为 $u^2P,uvP,v^2P$ 全为整数。又 $(B')^2P\le h_P$，故

$$
 B^2P\ge e^{-2}h_P^{-1}.
$$

于是对 $T_i\ge2$ 有

$$
 D_i^2P\ge (T_i^2-2)B^2P+2ABP
 \ge\frac{T_i^2}{2e^2 h_P}+2\delta h_P
 \ge \frac{2\sqrt{\delta}}{e}T_i .
$$

取下确界即证定理 2。若 $c\ne0$，由有理对偶知 $c(B)>0$，所以 $c(D_i)\asymp T_i$。这里不对一个消失在某些例外素除子上的拉回类使用光滑情形的 $l$ 下界。

## 六、二元不可约三次型的直接差距

在秩二且 $F$ 为有理不可约二元三次式时，取一条边界 $B$ 和内侧 ample 有理类 $A$。$B$ 的射影坐标为三次无理数。$f_P$ 在有理坐标中是非零整二次式，因为 $f_P(A)>0$，所以 $B^2P\ne0$。固定 $B$ 的归一化后，两个其他实共轭值的绝对值均至多为固定常数乘 $h_P=A^2P$。这是由于固定格基的每个向量均可用 $mA$ 的正负序夹住，再将两个 nef 类与 $P$ 相交。三次域的范数给 $B^2P\gtrsim h_P^{-2}$。上一节同样给出 $ABP\gtrsim h_P$。取内侧连分数序列 $D_i=T_i B+t_i A$，由[端点坏逼近性](core.md#因子与秩) 有 $t_i\asymp T_i^{-1}$，故 $D_i^3\asymp T_i$。仅据这两个估计得到

$$
 D_i^2P\gtrsim T_i^2 h_P^{-2}+h_P\gtrsim T_i^{2/3}.
$$

这一直接估计弱于定理 2。在没有额外论证时不能把三次域当作二次域，也不能把上式当作 $l_Z(D_i)\gtrsim D_i^3$。
