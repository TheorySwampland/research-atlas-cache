# 实极点共振强制保留选中原子

沿用[带标签的一阶表示](module.md)。物理空间上记
$$
              H_g=b\,p(g),\qquad H_1=b,\qquad
              H_g^{\rm a}=\sum_y l_y g(y)
$$
其中 $g$ 为有界连续非负函数，$p$ 为已加回质心的位置概率。采用[有界剖面向内性及原子拆分](../global/sparse.md)。在 $\mathcal K$ 中用[提升 (2)](module.md#固定权及目标) 得到相应强连续群，其生成元分别记为 $\widetilde H_g,\widetilde b,\widetilde H_g^{\rm a}$。有
$$
 \boxed{\qquad
         \widetilde H_g\ \ge\ \widetilde H_g^{\rm a}
                        \ \ge\ L_*\,g(Y_*)\ \ge 0 .
           \qquad}                                                   \tag{1}
$$
特别 $\widetilde b\ge L_*\ge d>0$。结论对**两份楔表示生成的整个空间**成立。仅在 $\delta$ 的像上由标记定义即可看出，难点是任一侧的代数作用后仍然成立。以下为候选数学推导。

## 排除物理频带逸出

大空间中物理谱的逐坐标乘子仍记为 $\widehat Z$。有
$$
          \|\widehat{\mathbf1_{\{b>R\}}}\zeta\|\longrightarrow0
                           \qquad(\zeta\in\mathcal K).
                                                                    \tag{2}
$$
在 $\mathcal K_0$ 由[逐坐标交织 (3)](module.md#固定权及目标)及标记内积得出。对 $A\in\mathcal N$ 取 $[b,A]$ 有界。由于[嵌入 (4)](module.md#把单个-stinespring-空间放进物理空间超积) 中单坐标的左作用是 $U_j A U_j^*$，且 $[b,U_j]=0$，有
$$
     \|\widehat{\mathbf1_{\{b>R\}}}\,\pi(A)
                       \widehat{\mathbf1_{\{b\le L\}}}\|
            \le R^{-1}\big(\|[b,A]\|+L\|A\|\big)
$$
在逐坐标大空间的相应表示上成立。对 $\pi(A)\mathcal K_0$ 先截到 $L$，再送 $R$ 到无穷，得 (2)。由[单侧生成 (5)](module.md#单侧生成和酉限制) 和正规性推广到全部空间。

因此在 $\mathcal K$ 中取 $\widetilde b,\widetilde H_g,\widetilde H_g^{\rm a}$ 的有界连续联合函数时，它们与物理谱上先取同一函数再作逐坐标提升相同。具体地，对固定向量取其联合谱测度，逐坐标的测度因 (2) 及物理上 $0\le H_g^{\rm a}\le H_g\le\|g\|_\infty b$ 而紧。可用 $C_0$ 函数上的正泛函及递增截断给其极限测度。联合 Fourier 变换由提升群的定义完全相同，故测度相同。极化后，作用在 $\mathcal K$ 上的压缩是所需算子。对函数的绝对值平方再作同样比较，范数亦相同，所以实际像留在 $\mathcal K$。从而 (1) 中只剩第二个不等式待证。这一步不能只凭逐个实时间的酉群强连续便略去 (2)。

## 一个格内的实极点

按[分辨标签](module.md#同时分辨位置和动量) 的分片，取 $\rho\downarrow0$，$\epsilon=\sqrt\rho$。第 $j$ 格位置区间为 $I_j$，动量代表为 $l_j$。对固定 $c\ge0$，令
$$
    \lambda_j=l_j+\epsilon,\qquad
    V_j=\exp\left(2ic\epsilon
                    \sum_{y\in I_j}
                        \frac{l_y}{\lambda_j^2-l_y^2}\right).
                                                                    \tag{3}
$$
这里及下文 $j$ 指标签格，与 (2) 证明中的内层近似序号无关。由[内相位 (7)](../global/inner.md#一对逼近实轴的零点)，$V_j$ 固定真空且向内，有限个极点在每份分割下都只涉及零测坏集。直接在各格作用其逐坐标提升再作直和，记为 $\mathscr V_\rho$。它不要求在取极限以后仍归属于某一份物理乘子的提升。

对任意固定 $\xi\in\operatorname{Dom}\sqrt S$，有
$$
       \|(\mathscr V_\rho-e^{ic})\delta^{(\rho)}\xi\|
                          \longrightarrow0 .
                                                                    \tag{4}
$$
其逆用共轭相位。确实左侧平方为
$$
           \sum_j\langle \xi,\ m(f_j)|V_j-e^{ic}|^2\xi\rangle .
$$
固定一份共同谱点并取任一入选的原子 $(y,l)$，$l\ge d$。凡 $f_j(y,l)>0$ 的格，都有 $|l-l_j|\le2\rho$，故选中的这一项满足
$$
               2\epsilon\,l/(\lambda_j^2-l^2)\to1.
$$
同一位置格中的其余原子，对每个固定谱点最终都小于 $d/2$。这是因为质量至少 $d/2$ 的原子个数有限，不同原子位置不同。其余项的相位绝对值总和至多 $C_{c,d}\epsilon b$。于是即使不同位置处有重合动量，(4) 仍成立。按 $4m(f)$ 支配积分即可。

## 低读数输出带

写 $H=H_g^{\rm a}$。先固定 $R<\infty$ 和 $q\ge0$，令
$$
                 P=\mathbf1_{\{b\le R,\ H\le q\}}.
$$
取任意连续标签函数 $h$，其紧支满足 $l g(y)>q+2\eta$，$\eta>0$。只考虑 $h(y_j,l_j)\ne0$ 的格。对充分小 $\rho$，若某个物理谱点在 $P$ 内，则其位于 $I_j$ 的任何原子的动量 $l'$ 都与 $\lambda_j$ 相隔至少一个统一的正数。否则由紧集上的一致连续性，$l' g(y')>q$，与 $H\le q$ 矛盾。因此
$$
            \sup_{j:\ h(y_j,l_j)\ne0}
                        \|P(V_j-1)\|\le C_{g,h,c,R,\eta}\epsilon.
                                                                    \tag{5}
$$
确实 $\lambda_j\ge d$，分母绝对值有统一正下界，分子总和至多 $b$。同样 $P m(f_j)=0$ 于全部这些格。记逐坐标提升的 $P$ 仍为 $\widehat P$，其在取标签超积之前的各次直和上还用相同记号。由 (3) 的逐坐标交织，
$$
                   \widehat P\,\delta_j\zeta=0
                         \qquad(\zeta\in\operatorname{Dom} b)
                                                                    \tag{6}
$$
对这些格成立。

## 共振相位的两个方向

取 $A\in\mathcal N,B\in\mathcal N'$ 都对 $b$ 平移光滑。因 $V_j$ 向内且与 $b$ 交换，$\operatorname{Ad}V_j(A)$ 仍是这种左算子。对当前格用 (6)、[Leibniz (3)](leibniz.md#一阶的算子实现)和[提升 (2)](module.md#固定权及目标)，得到
$$
 \begin{split}
     0&=\widehat P\,\delta_j\big((V_j A V_j^*)B\Omega\big)\\
      &=\widehat P\Big(
          \widehat V_j\pi_j(A)\widehat V_j^*\,\delta_j(B\Omega)
                  +\pi'_j(B)\widehat V_j\,\delta_j(A\Omega)\Big).
 \end{split}                                                        \tag{7}
$$
乘 $h(y_j,l_j)$ 对格作直和。由 (5) 把最左的 $\widehat V_j$ 删掉，误差至多统一的 $O(\epsilon)$ 乘 $\|A\|\|h\|_\infty\|\delta^{(\rho)}(B\Omega)\|$。其余两处分别由 (4) 代成 $e^{-ic}$ 和 $e^{ic}$，只用两表示的范数界。取标签超积即得
$$
      e^{-ic}\widehat P h(Y_*,L_*)\pi(A)\delta(B\Omega)
       +e^{ic}\widehat P h(Y_*,L_*)\pi'(B)\delta(A\Omega)=0.
$$
用 $c=0,\pi/2$，两个向量分别为零。由单侧生成、$\mathcal N'\Omega$ 中平移光滑向量的图稠密性和正规性，得到
$$
                         \widehat P h(Y_*,L_*)\mathcal K=0 .
$$
在物理谱上取支在 $b<R,\ H<q$ 的连续函数右乘该投影仍是自身，按 (2) 之后的联合函数比较可传到提升的谱。放大 $R$，取可数个 $q,\eta$ 和支撑穷尽，就得 $\widetilde H_g^{\rm a}\ge L_* g(Y_*)$，证毕。仅用 $g=1$ 时也可把 $P$ 直接取为 $b$ 的低带。

## 扣去标记的正向作用

由 (1)，
$$
     \widehat H_g^{\,\rm rem}=\widetilde H_g-L_*g(Y_*),
       \qquad b_{\rm rem}=\widetilde b-L_*
$$
是非负、强交换的生成元。右侧标记乘子与两份表示对易，故其扣除不改变 (2) 的共轭关系。对 $g=1$，得到一份光向能量非负的两楔表示。对 $g\ge0$，同样可从 $\widetilde H_g^{\rm a}$ 扣除这一项。$0\le\widehat H_g^{\,\rm rem}\le\|g\|_\infty b_{\rm rem}$ 由对 $\|g\|_\infty-g$ 使用 (1) 即得。本页没有把法向平移 $a$ 提升到同一空间，也没有假定余空间等价于物理真空表示。
