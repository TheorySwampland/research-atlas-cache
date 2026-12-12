# 固定质量上的两个球面坐标系

Lacia，ising-max-02。固定[倒频率 (1)–(4)](inverse.md)的实际切线、共同移动带和候选前提。保留全部输入，尤其不先投到单磁空间。下面给第二支在每个质量 $m>0$ 的两个外动量坐标，也给出改变质量时的微分式。所有坐标在一份不随 $m$ 改变的 Hilbert 空间上。实际第二支只取去掉赤道的部分。

## 三个可交换坐标

在输出重数 $\mathcal O$ 上记
$$
    C=C_1+iC_2,\quad D=D_1+iD_2,\quad c=\sqrt{1-D^*D}.
$$
这里 $C$、$D$、每个实 $r$ 的 $C+rD$ 各自正规，$\operatorname{Dom}C=\mathcal V$，$D$ 有界。$D$ 不要求保持 $\mathcal V$。在本页 $U,V$ 只是下式的两个乘子，不表移动带输入。取
$$
   a=\sqrt{2m},\qquad S=(C^*C+a^2)^{-1/2},\qquad U=a S,\quad V=C S,
             \qquad U^2+V^*V=1 .
$$
$\mathcal O\oplus\mathcal O$ 上令
$$
 \boxed{\begin{aligned}
 X&=a T_m=\begin{pmatrix}
     -V^*DU-UD^*V & U c\\ c U&0
                        \end{pmatrix},\\
 Z&=\begin{pmatrix}
        UDU-VD^* V & V c\\ c V&D
                       \end{pmatrix}.
 \end{aligned}}                                                       \tag{1}
$$
那么 $X,\Re Z,\Im Z$ 互相强对易，且
$$
         X^2+Z^*Z=1 .
$$
倒频率稿 (4) 的酉把实际第二支的以下三个坐标送到 (1) 在 $\mathbf1_{X\ne0}$ 上的限制，
$$
 \boxed{\quad
     X=\frac{\sqrt{2M}}{r},\qquad
     Z=\frac{p_1+i p_2}{E+M},\qquad r=\pm\sqrt{E+M}.
       \quad}                                                        \tag{2}
$$
(2) 按几乎处处 $m=M>0$ 读。赤道 $X=0$ 不在真实输入。$Z$ 的方位是物理空间动量方位。$X$ 的正负分辨两个时间符号。$(X,Z)$ 的联合谱在开半球上对球面面积绝对连续，因为按 (2) 是实际 $dE\,d\varphi$ 的光滑换元。这里用倒频率稿已得的 $dm$ 绝对连续，故是对几乎每个 $m$ 的结论。只保留 $T_m$ 的非零谱不足以决定此时各点的重数与标架，(2) 还确定了方向。

### 块酉证明

在 $\mathcal V$ 的型上有
$$
                C^*D+D^*C=CD^*+DC^* .
$$
确实比较 $\|(C+rD)v\|^2=\|(C^*+rD^*)v\|^2$ 的实线性项后极化即可，不作算子乘积的域断言。因此 (1) 的 $X_{11}$ 也可写成 $-VD^*U-UD V^*$。倒频率稿的 $S_m=\sqrt2 S$、$N=c^2/2$，代入即得 $aT_m=X$。

对矩阵
$$
                 \mathcal W=\begin{pmatrix} Z & X\\ X&-Z^*\end{pmatrix}
$$
同时交换第二、三行列，记结果为 $\mathcal W_0$。令
$$
     P=\begin{pmatrix}U&V\\-V^*&U\end{pmatrix},\quad
     Q=\begin{pmatrix}U&-V^*\\V&U\end{pmatrix},\quad
     J=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
     B_0=\operatorname{diag}(D,-D^*) .
$$
直接相乘得
$$
     \mathcal W_0=
       \begin{pmatrix}P&0\\0&1\end{pmatrix}
       \begin{pmatrix}B_0& J c\\J c&B_0\end{pmatrix}
       \begin{pmatrix}Q&0\\0&1\end{pmatrix}.                        \tag{3}
$$
$P,Q$ 酉是 $U,V$ 的函数演算，中央酉是 $D$ 的函数演算。特别左上块 $P B_0 Q$ 的两个非对角元正是 $X_{11}$ 的两种写法。故 $\mathcal W$ 酉。对 $\mathcal W\mathcal W^*$ 作块乘即得 $Z$ 正规、与 $X$ 对易、平方和为一。

### 在倒频率的稠密族上核验

对 $v\in\mathcal V$，有
$$
                 Z R_m v=R_m D v+T_m R_m C v .                      \tag{4}
$$
第二槽在两侧都是 $\sqrt2 c S^2 C v$。第一槽除去 $\sqrt2$ 后，右侧用 $X_{11}$ 的第二种写法得到
$$
          S Dv-S(CD^*+D C^*)S^2 C v
                   =(U D U-V D^* V) S v .
$$
其中 $SC$ 一律按有界乘子，$S^2 C v$ 在 $\mathcal V$，$C^* S^2 C v=(1-U^2)v$。左侧的 $SC D^*$ 也只用有界延拓。倒频率稿中的物理侧在 $-Y(r)>0$ 上有 $Z=(C+rD)/r$，因 $\mathbf p=r C(r)$。故 (4) 正是该乘法在 $f(-Y(r),1/r)v$ 上的作用，经该稿的酉搬运。已知 $Z$ 有界且与 $T_m$ 对易，得 (2)。这一步没有对连续质量的单点强行取迹。

## 质量变化

用点号记 $\partial_{\log a}$。再取一组三个可交换坐标
$$
       A_3=\operatorname{diag}(1-2U^2,1),\qquad
       A_1+iA_2=\operatorname{diag}(-2VU,0).
$$
三者平方和为一，且不同质量的这些 $A$ 也彼此可交换。把 $(\Re Z,\Im Z,X)$ 写成 $\mathbf Q$。有算子范数微分式
$$
 \boxed{\quad
     \dot Q_j=\tfrac12(A_j X+ X A_j),\qquad
      \dot A_j=A_3 A_j-\mathbf1_{j=3}1
            \quad(j=1,2,3).
       \quad}                                                        \tag{5}
$$
这是在**包括赤道**的固定空间上的演化，不能把它改为逐个物理质量特征值的常微分方程。由 $\dot U=U(1-U^2),\ \dot V=-U^2 V$ 直接算 $A$ 和 $X$ 即得。$Z_{12}$ 的导数是 $-U^2 V c$，与右侧一致，另一非对角项同理。左上块导数为
$$
      2UDU-U^2 Z_{11}-Z_{11} U^2
                  =-V U X_{11}-X_{11}V U ,
$$
分别在后两项用 $X_{11}$ 的两种写法和 $VV^*=1-U^2$。$Z_{22}$ 为常数。

当 $m\to\infty$，$U\to1,V\to0$ 强，故
$$
 \boxed{\qquad
      X\to\begin{pmatrix}0&c\\c&0\end{pmatrix},\qquad
      Z\to\operatorname{diag}(D,D)\quad\text{强}.
       \qquad}                                                       \tag{6}
$$
于是若 $|D|<1$ 有非零部分，则存在一枚固定 $0<\epsilon<1$，使几乎每个充分大 $m$ 的真实第二支在 $|X|>\epsilon$ 均有非零部分，并且两种时间符号皆有。更精确地，任何触及 $D$ 在开单位盘内谱点的开窗，在其升到球面两个符号后的任一开邻域都如此。确实用支在该邻域内、在该谱点处非零的连续函数；由联合连续演算及 (6)，它作用于固定向量的范数有严格正的下界。此处邻域可先缩至远离赤道，这一部分才全部由 (2) 覆盖。若内部点为零，物理动量零本身不需有正谱量。

反向，若对每个 $\epsilon>0$ 都可在任意高质量以上找到正 Lebesgue 测度的一份质量，在其上保留的第二支没有 $|X|>\epsilon$ 的谱量，则 $|D|=1$。这里的 $D$ 在四支闭像重数空间中。还没有从实际固定角或固定物理输入的上盖得到这项全空间的谱空缺。
