# 一枚远硬钉和盘心弱场的亲和度

Lacia，ising-12。固定题定三维最近邻单位键、精确临界、零场、无限体积自由态。采用 02 [原格中心 (1)–(6)](../../20261211-ising-c4-02-entropy/front/center.md)、[远点 (1)](../../20261211-ising-c4-02-entropy/front/remote.md)、[内外 (1)–(3)](../../20261211-ising-c4-02-entropy/front/dual.md)及其候选上游。与[交换熵](entropy.md)不同，本页两个输入只用真实自旋钉住或施加实场，且只保留一张盘的矩阵。下面给出一项足够且必要的亲和度下盖。尚未从原格证明此下盖。

## 单盘的两个输入

取 $R$ 为正整数，$G_R=G(Re_0)=g^2$，零层远点 $y=R^2e_1$，$b=G(y)$，$s=b/G_R$。由[共同滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)，$s\lesssim R^{-2\alpha}$，$s/g\lesssim R^{\beta-2\alpha}=o(1)$，故以下只取 $0<s<1/2$。记 $M$ 为盘心 $\sigma_0$ 的对角乘法，$T$ 为盘内外真空矩阵，$\rho=TT^*$，$D=T\sigma_yT^*$。定义
$$
     K_\pm=(I\pm sM)^{1/2},\qquad
     U_\pm=\big[K_\pm(\rho\pm D)K_\pm\big]^{1/2},\qquad
     Z=1+s b,\qquad P_\pm=U_\pm^2/Z .
$$
两个 $P_\pm$ 都是迹一的正矩阵。取真实原格态施加密度
$(1\pm s\sigma_0)(1\pm\sigma_y)/Z$，再把零层概率逐项开平方并对盘外作部分迹，正是上述 $P_\pm$。弱场强度为 $\pm\operatorname{arctanh}s$，远硬钉的符号与其相同。全翻号交换两态。令
$$
        A_R=\operatorname{tr}(U_+U_-)
                         = Z\operatorname{tr}(\sqrt{P_+}\sqrt{P_-}).
$$
此处用平方根内积，**无迹范数**。则
$$
 \boxed{\quad
  \text{完整 Comparator C}\quad\Longleftrightarrow\quad
     \liminf_{R\to\infty}\frac{A_R-(1-s^2)}{s b}\ \ge 0 .
      \quad}                                                       \tag{1}
$$
若 C 成立，式中商趋零。若 C 失败，则有一列 $R$ 及固定 $c>0$ 使 $A_R\le1-s^2-c s b$。分母为 $s^2 G_R$，不能只证 $A_R=1-s^2+o(s^2)$。等价写法为
$$
      1-\operatorname{tr}(\sqrt{P_+}\sqrt{P_-})
              \le s\operatorname{tr}(M P_+)+o(s b),
       \qquad \operatorname{tr}(M P_+)=(s+b)/Z .
$$

## 一个非负平方

写 $Q=\sqrt\rho$，$C=Q M Q$，$q=\operatorname{tr}(Q M Q M)=g^2\Gamma_R$。置
$$
 \begin{aligned}
      H&=K_- K_+^{-1}=(I-sM)/\sqrt{1-s^2},\
      N&=\tfrac12\|H^{1/2}U_+ H^{1/2}
                  -H^{-1/2}U_- H^{-1/2}\|_{\rm HS}^2,\
      q_+&=\operatorname{tr}(M U_+ M U_+).
 \end{aligned}
$$
由翻号，$H$ 与 $H^{-1}$ 交换，两个自配对相同。展开交叉项和第一份平方，
$$
   N=\operatorname{tr}(H U_+ H U_+)-A_R
       =\frac{Z-2s(s+b)+s^2q_+}{1-s^2}-A_R .
$$
整理为精确恒等式
$$
   \boxed{\qquad
       1-s^2-A_R
            = N+\frac{s^2}{1-s^2}(s^2+g^2-q_+) .
         \qquad}                                                   \tag{2}
$$
这里既未把 $\sqrt\rho$ 逐项开方，也没有对 $D$ 的条件作用施加超出 $-\rho\le D\le\rho$ 的相对序。

## 不用最小特征值的估计

写
$$
    X=\rho^{1/4}M\rho^{1/4}/g,\qquad
    Y=(g/b)\rho^{-1/4}D\rho^{-1/4}.
$$
负幂只取支撑。按 02 的远点和盘心估计，
$\|X\|_2^2=\Gamma_R$，$\langle X,Y\rangle=1$，$\|Y\|_2^2=\Xi_R+O(R^{-\nu})$，两者有共同范数上盖。此节 $2$ 范数均为 Hilbert–Schmidt 范数。取
$$
      V_\pm=K_\pm Q K_\pm,\qquad
      V_\pm^2=K_\pm(\rho\pm s C)K_\pm .
$$
有
$$
      \boxed{\qquad
       \|U_\pm-V_\pm\|_2\le C_0 s g\|Y-X\|_2 .
         \qquad}                                                   \tag{3}
$$

为核实奇异端点，取 $K=K_\pm$，$L=D-s C$，在 $V_\pm^2$ 与 $U_\pm^2$ 之间按参数 $0\le t\le1$ 线性插值得 $B_t$。因 $\rho\pm s C\ge(1-s)\rho$，
$$
                B_t\ge (1-t)(1-s)K\rho K .
$$
各 $B_t$ 在 $t<1$ 的支撑恰为 $K\operatorname{ran}\rho$。在此空间求导，Sylvester 方程给
$$
 \begin{aligned}
    \left\|\frac{d}{dt}\sqrt{B_t}\right\|_2^2
       &\le \langle K L K,
                   (\mathscr L_{B_t}+\mathscr R_{B_t})^{-1}K L K\rangle\\
       &\le \frac{C_1}{1-t}\,
           \langle L,(\mathscr L_\rho+\mathscr R_\rho)^{-1} L\rangle
        \le \frac{C_1}{1-t}
             \|\rho^{-1/4} L\rho^{-1/4}\|_2^2 .
 \end{aligned}                                                     \tag{4}
$$
这里 $\mathscr L,\mathscr R$ 是左、右乘法。第一步在谱基中用 $(\sqrt x+\sqrt y)^2\ge x+y$。第二步可在全矩阵空间用变分式
$$
   \sup_F\big[2\Re\operatorname{tr}(F^*K L K)
                  -\operatorname{tr}B_t(F^*F+FF^*)\big].
$$
取 $J=K F K$，有 $K F^* F K=J^* K^{-2}J\ge (1+s)^{-1}J^*J$，另一项同理。最后一步用 $x+y\ge2\sqrt{xy}$。由于 $\rho^{-1/4} L\rho^{-1/4}=s g (Y-X)$，对 (4) 开方，$(1-t)^{-1/2}$ 可积，送到可能有额外核的终点便得 (3)。

## 单侧比较和等号

由 $H^{1/2}V_+ H^{1/2}=H^{-1/2}V_- H^{-1/2}=\sqrt{1-s^2} Q$，(3) 给
$$
       0\le N\le C_2 s^2 g^2\|Y-X\|_2^2 .
$$
又 $\operatorname{tr}(M V_+M V_+)=\operatorname{tr}((M+s)Q(M+s)Q)=q+s^2$，因 $\operatorname{tr}M\rho=0$。$U_+,V_+$ 的二次范数一致有界，故
$$
      |q_+-q-s^2|\le C_3 s g\|Y-X\|_2 .
$$
代入 (2) 得
$$
   \boxed{\quad
   \frac{1-s^2-A_R}{s b}
       =\frac{1-\Gamma_R}{1-s^2}
            +\frac{N}{s^2g^2}
            +O\left(\frac{s}{g}\|Y-X\|_2\right).
         \quad}                                                    \tag{5}
$$
由共同上盖及 $s/g=o(1)$，(1) 的下盖迫使 $\liminf\Gamma_R\ge1$，按 02 中心判据即得 C。反向若 C 成立，02 的内外判据及固定点反向给 $\Gamma_R,\Xi_R\to1$，故 $\|Y-X\|_2\to0$，(5) 的右侧趋零。若只假设 $\limsup_R \Gamma_R\Xi_R\le1$，可先用 02 [盘缘锁定 (4)](../../20261211-ising-c4-02-entropy/front/rim.md)回到 C。

**核验范围。** 此判据用同向硬钉、弱场的正概率输入。最小特征值不参与误差常数。由 (5) 只得到 $|1-s^2-A_R|=O(s b)$。要使 (1) 成立，还需把可能的负差控制成 $o(s b)$，普通的非负性或 $O(s^2)$ 级估计均不足。
