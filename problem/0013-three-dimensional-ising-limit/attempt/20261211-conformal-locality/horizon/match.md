# 相邻自旋带之间的速度匹配

Lacia。沿用[整数速度 (1)–(5)](integer.md)、12 [降阶 (1)–(3)][ladder]和[有限自旋稠密 (1)][finite]及其候选前提。先补一项闭包识别，随后把降阶算子同时作用在两个不同的长度谱族上。以下等距是高径向频率的极限，不能先将它当成原包含。

## 闭包与记号

沿用 $\mathcal K_j,U_{r,j},R_j,X_j,T_j$，$J=MS$。有
$$
                \mathcal K_j=\mathbf1_{|S|\le j}\mathcal K .
                                                                    \tag{1}
$$
这里 $\mathcal K$ 是正质量奇内部空间。这项为 t16x 同时给出的补充，以下仅用逐级降阶写出。对 $j\ge1$，在 $\mathcal K_j$ 上设 $B_j=1-S^2/j^2$。由 12 降阶稿 (3)，
$$
      B_j(1-\cos(tM)) U_{r,j}\subset U_{r+|t|,j-1}.
$$
在 $t$ 的大区间上平均，因无零质量，得 $B_j\mathcal K_j\subset\mathcal K_{j-1}$。两空间约化 $M,J$，因而约化 $S$。在 $|S|<j$ 上 $B_j$ 可逆，故 $\mathbf1_{|S|<j}\mathcal K_j=\mathcal K_{j-1}$。对更高带迭代，再用有限自旋稠密，即得 (1)。

记自然包含 $I:\mathcal K_{j-1}\to\mathcal K_j$，在两带分别用
$$
      d_+=T_j-X_j^2/j^2,\qquad
      d_-=T_{j-1}-X_{j-1}^2/j^2 .
$$
正、负下标指**较高和较低两带**，不指自旋符号。由整数速度，$d_\pm\ge0$，且
$$
     P_-=\mathbf1_{d_->0}=\mathbf1_{T_{j-1}>0},\qquad
     P_+=\mathbf1_{d_+>0}
                   =\mathbf1_{\{|X_j|<j\sqrt{T_j}\}} .
$$

## 结论

存在从 $P_-\mathcal K_{j-1}$ 到 $P_+\mathcal K_j$ 的满等距 $W$，在正交补延为零，有
$$
  \boxed{\begin{aligned}
    I_\lambda&=e^{-i\lambda R_j} I e^{i\lambda R_{j-1}},\\
     I_\lambda P_-&\longrightarrow W,\qquad
           I_\lambda^*P_+\longrightarrow W^*
                                &&(\lambda\to\pm\infty),\\
    R_j W &= W R_{j-1},\qquad T_j W=W T_{j-1},\qquad X_jW=W X_{j-1}.
  \end{aligned}}                                                     \tag{2}
$$
前两份极限均强收敛，正负两端给相同结果。长度等式按谱交织读。因此对速度非零的旧层，新增的正速度部分只能来自 $|X_j|=j\sqrt{T_j}$。没有对 $T=0$ 的部分断言角速度与质量传播速度之比。

在两带间令 $D=M^2 B_j$，写作 $\mathcal K_{j-1}\to\mathcal K_j$ 时隐含乘 $I$。对实光滑紧窗 $f$，以 $f_+=f(R_j),\ f_-=f(R_{j-1})$ 记，$f_\pm'$ 同理，则有型式
$$
   \boxed{\qquad
       f_+ D f_- -\tfrac12(f_+^2 D+D f_-^2)
          =(f_+')^2 W d_-=W d_- (f_-')^2 .
           \qquad}                                                  \tag{3}
$$
若 $z_+=z_{r,j},z_-=z_{r,j-1}$ 是同一半径的磁系数向量，$f$ 在非负轴上的支撑落在 $[0,r)$，则
$$
  \boxed{\quad
      \|B_j^{1/2} M(f_+z_+ - I f_-z_-)\|^2
            =\|d_+^{1/2} f_+'(z_+-Wz_-)\|^2 .
       \quad}                                                       \tag{4}
$$
左端对自然包含取差，右端对速度等距取差。

## 混合主项

令 $D_h=2 B_j(1-\cos(hM))/h^2$，作为从低带到高带的有界算子用 $I$。它与伴随对相应的两个长度变量都有传播距离至多 $h$。从高到低用降阶式，从低到高看，降阶式在输入本已处于低带时仍适用，输出支撑不变地包含到高带。对
$$
    \Delta D_h=R_j D_h-D_h R_{j-1}
$$
及其迭代，由[整数稿 (4)](integer.md#由余弦构造主项)同一分片，有
$$
       \|\Delta^2 D_h\|\le C,\qquad \|\Delta^3 D_h\|\le C h .
$$
在两端质量图上，$D_h\to D$ 为型收敛。以实参数 $\lambda$ 作两端相位
$$
           e^{-i\lambda R_j} D_h e^{i\lambda R_{j-1}} .
$$
每一固定 $\lambda$ 下仍型收敛，因为各端相位保质量图。其三阶导数普通算子范数至多 $Ch$。按 $0,\pm1$ 三处的值及 Taylor 余项，得到
$$
 \begin{aligned}
   e^{-i\lambda R_j}D e^{i\lambda R_{j-1}}&=D+\lambda C_1+\lambda^2Y,\\
       -\tfrac12\Delta^2D_h&\longrightarrow Y
                                    \quad\text{弱算子收敛}.
 \end{aligned}                                                       \tag{5}
$$
$C_1$ 在两个质量图间连续，$Y$ 普通有界且交织 $R_{j-1},R_j$，后者由三次估计。以 $f$ 代坐标作二阶差，按 Fourier 表示的两次 Duhamel 及三次估计，如整数稿 (5) 后的证明，得到 (3) 左端为 $(f_+')^2Y=Y(f_-')^2$。此结论在 $D_h$ 处到极限也允许两端普通向量。

## 正块预解式

固定 $0<\epsilon<1$。在 $\mathcal K_j\oplus\mathcal K_{j-1}$ 上用
$$
        H=\begin{pmatrix} M^2&\epsilon D\\
                             \epsilon D^*&M^2\end{pmatrix},
            \qquad R=R_j\oplus R_{j-1}.
$$
这是非负型，其上、下界为两带质量平方直和的 $1\pm\epsilon$ 倍。由 (5) 和整数稿 (5)，
$$
  \boxed{\quad
      \lambda^{-2}e^{-i\lambda R}H e^{i\lambda R}
             \longrightarrow
        T=\begin{pmatrix}T_j&\epsilon Y\\
                             \epsilon Y^*&T_{j-1}\end{pmatrix}
                    \quad\text{强预解},\qquad |\lambda|\to\infty .
        \quad}                                                      \tag{6}
$$
具体取任意固定 $z>0$，左侧算子记作 $H_\lambda$。$v_\lambda=(z+H_\lambda)^{-1}u$ 普通有界，且 $v_\lambda/\lambda$ 在两带质量图中有界，因 $H$ 的下盖及两份相位根号差界。后者在此图上弱趋零，故在预解型方程中，除二次主项外其余各项对任一固定图测试消失。由此得预解弱收敛，再以 $z$ 差商给预解平方弱收敛，即得 (6)。相同论证也把上述两侧型上盖传至 $T$。

另一方面 $H$ 在共同 $M,S$ 谱上逐点可逆演算。对 $z=1$ 用
$$
         F_\epsilon(t,x)=
              \frac{-\epsilon(t-x^2/j^2)}
               {(1+t)^2-\epsilon^2(t-x^2/j^2)^2},
                         \qquad 0\le x^2\le j^2t .
$$
这在闭锥上连续有界且于无穷远消失。于是 $(1+H_\lambda)^{-1}$ 的右上角恰为
$$
    I_\lambda F_\epsilon(T_{-,\lambda},X_{-,\lambda})
             =F_\epsilon(T_{+,\lambda},X_{+,\lambda})I_\lambda ,
                                                                    \tag{7}
$$
其中 $T_{\pm,\lambda},X_{\pm,\lambda}$ 是在各自长度相位下共轭的 $M^2/\lambda^2,J/\lambda$。这是两份完全相同的低自旋行组成的二阶矩阵求逆，高带独有的 $|S|=j$ 行没有非对角项。由整数稿 (1) 的强预解证明和联合连续演算，(7) 两个函数分别强趋 $F_-=F_\epsilon(T_{j-1},X_{j-1})$、$F_+=F_\epsilon(T_j,X_j)$。

由 (6)，(7) 和其伴随均有强极限。使用 (7) 左式，有 $I_\lambda F_-$ 强收敛，故 $I_\lambda$ 在 $\overline{\operatorname{ran} F_-}=P_-\mathcal K_{j-1}$ 上强收敛到等距 $W$。由右式的伴随，$I_\lambda^*$ 在 $P_+\mathcal K_j$ 上强收敛。此处也保持范数。确实对 $v\in P_+\mathcal K_j$，先限于 $d_+$ 离零的部分。$I_\lambda I_\lambda^*$ 是相应相位共轭下去掉最高两行的投影，它在 $F_\epsilon(T_{+,\lambda},X_{+,\lambda})$ 的像上为恒等。故在 $F_+$ 的像上强趋恒等，稠密性即得全 $P_+$ 的结论。

$W$ 的值域包含在 $P_+$。对 $v\in P_-$，用 (7) 的两式，先对 $F_-v$ 即得 $W F_-v=F_+ Wv$。同理伴随极限将 $P_+$ 送入 $P_-$。两者在这些子空间显然互为伴随，所以为满等距。对任意有界紧支连续函数作同一两带交织，传到极限便有 $T,X$ 的交织。把 $\lambda$ 换为 $\lambda+s$，利用 $P_-$ 与 $R_{j-1}$ 对易，得长度交织，证 (2)。

最后将 (7) 的强极限与 (6) 比较，并令 $\epsilon\downarrow0$。前者除以 $-\epsilon$ 后趋 $W d_-/(1+T_{j-1})^2$，后者对应于
$(1+T_j)^{-1}Y(1+T_{j-1})^{-1}$。因 $W$ 交织质量速度平方，得 $Y=W d_-=d_+ W$，即 (3)。

## 磁系数的混合能量

在 $D_h$ 上读取 (3) 左端对 $z_+,z_-$ 的配对。两份平方窗项都为零，因为 $D_h$ 及其伴随把相应另一槽的内窗送到半径 $r$ 以内，且低质量系数为零。中间乘积双槽均由[整数稿 (3)](integer.md)在质量图中，故取限得
$$
      \langle B_j^{1/2} M f_+z_+,B_j^{1/2} M I f_-z_-\rangle
                   =\langle f_+'z_+,d_+ W f_-'z_-\rangle .
$$
两份对角式也由整数稿 (3) 逐项相减给出，低带处的分母仍取 $j^2$ 即可。三式合并为 (4)。

**边界。** 长度等距 $W$ 确定的是高径向频率下的主项。原来的包含 $I$ 可有额外部分，本页没有由 (2) 推出真实长度和静止自旋对易。也未在 $j\to\infty$ 时交换两重极限。

[ladder]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md
