# 有限纵向零面段的真空波

固定一条实际磁切线。在[删带恢复 (1)–(4)](retain.md)外，采用本端[楔对偶及模反射][wedge]、08 [有号楔的代数 (1)–(3)][algebra]、05 [窄角位移的区域判据][notch]及其候选输入。这里用实际磁网。只需直楔时不要求有号横向轮廓的代数版本。

## 结论

写 $2du\,dv-dy^2$，$M$ 为右楔 $\{u<0,v>0\}$ 的代数。对有界光滑实横窗 $g$ 令 $H_g=b\int g\,d\lambda$，$M_g=e^{iH_g} M e^{-iH_g}$。常权就是沿 $v$ 平移。设 $0\le g\le L$，$0<L<\infty$，$g$ 紧支于有界开区间 $I$ 内，或 $g=L,\ I=\mathbb R$。令
$$
                  \mathcal N_g=M_{-g}\cap (M_g)' .
$$
这是两份楔之间有限光向区间的相对交换子代数。任取 $C\in\mathcal N_g$，减去真空均值，$w=C\Omega,\ w'=C^*\Omega$。$V_I=\lambda_{\rm ac}(I)$ 采用[删带恢复稿](retain.md)的**条件能量绝对连续**标记，允许改成较大的 $\lambda_{\rm at}(I)$。则
$$
 \boxed{\begin{aligned}
       \mathbf1_{\{V_I=0\}}w&=0,\\
       \|V_I^{-1/2}\mathbf1_{\{0<b\le B\}}w\|
               &\le C_* L B\,(\|w\|+\|w'\|)\qquad (L B\le1).
 \end{aligned}}                                                     \tag{1}
$$
第二行逆乘子在零处取零。对 $w'$ 同样成立。特别当整份能量在 $I$ 内几乎必然没有位置原子时，$\mathcal N_g$ 为标量。这里没有断言相对交换子必有非平凡元。$V_I>0$ 要求存在至少一枚可见原子，不等于要求所有位置都是这类原子。

## 删去的面带

取 $T_\epsilon=(-2L\tau,2L\tau)\times I$，$\tau=\sqrt2\epsilon$。记 $\mathcal A_\epsilon$ 为零时面上读 $T_\epsilon$ 外的有界乘法代数经 $B_\epsilon$ 推进后的像。对全部充分小的 $\epsilon$，
$$
                          [C,\mathcal A_\epsilon]=0.              \tag{2}
$$
确实面点 $(x,y)$ 被送到
$$
                 u=-\epsilon x/\sqrt2,\qquad v=x/\tau .
$$
$x>0$ 且 $x>2L\tau$ 时，点在 $W_g$ 内，因为 $v>L$。若 $x>0$ 而 $y\notin I$，对任一 $z\in\operatorname{supp}g$，
$$
                v+\frac{(y-z)^2}{-2u}
                         \ge \frac{\sqrt2\,|y-z|}{\tau} .
$$
右边在 $\epsilon$ 充分小时大于 $L$，由 $\operatorname{supp}g$ 与 $I^c$ 的正间隙；其余 $z$ 只需 $v>0$。故仍在 $W_g$ 内。$x<0$ 时由左右相反的判据落在 $M_{-g}'$ 所含的左区域。常权情形只需 $|x|>2L\tau$。先用严格内区的小块磁窗，再对所有面乘法取有界强闭包。$x=0$ 等边界线不增加一份资料，因面窗在薄邻域上的二次积分趋零。得到 (2)。

## 复共轭后的波

令 $\Theta$ 为 $L^2(\pi)$ 的复共轭，即物理时间反射。若 $\psi\perp\Omega$，则
$$
                        B_\epsilon\Theta B_\epsilon^*\psi
                                  \rightharpoonup0 .               \tag{3}
$$
由[楔模反射][wedge]，$x$ 反射乘 $\Theta$ 与推进交换。$x$ 反射把推进倒转，故左边为 $B_\epsilon^2\Theta\psi$。在真空补空间上 $b>0$，推进把任意固定 $b$ 正紧带送离每个这样的带。由带截断证明 (3)。该推导只对固定输入使用弱收敛。

置 $u=B_\epsilon^*\psi$，$v=\Pi_{T_\epsilon}u$，这里给出带外全部真面资料。用 (2) 得
$$
                    \langle C\Omega,B_\epsilon v\rangle
                           =\langle B_\epsilon\bar v,C^*\Omega\rangle .
$$
先取 $v$ 有界，将乘法移到第一槽即可，一般按二次截断。由 (3) 和 $\|\bar v-\bar u\|=\|v-u\|$，
$$
         |\langle w,\psi\rangle|
             \le(\|w\|+\|w'\|)
                  \liminf_{\epsilon\downarrow0}\|(1-\Pi_{T_\epsilon})u\| .
                                                                    \tag{4}
$$
因此 $V_I\psi=0$ 时由[删带恢复 (2)](retain.md)知左侧为零，得 (1) 第一行。若 $0<b\le B,\ LB\le1$，由该稿 (1) 对 $2L$ 得
$$
             |\langle w,\psi\rangle|
                    \le C_* LB(\|w\|+\|w'\|)\|V_I^{1/2}\psi\| .
$$
$V_I$ 与 $b$ 交换，取对偶即得第二行。若全部谱上 $V_I=0$，则 $C\Omega=0$，而 $\Omega$ 对 $M_{-g}$ 分离，故原算子只能为标量。

## 所测波的范围

若已知某个有界横窗在真空补空间的读数 $H_g$ 保留连续谱，这本身不会把其谱向量放到 $\overline{\mathcal N_g\Omega}$。尤其 t16w [横向支撑代数 (1)][support] 采用未截断的纵向楔。它给出的循环性不能直接用于这里的有限光向区间。若另外有 $\Omega$ 对某一 $\mathcal N_g$ 循环，则 (1) 迫使真空补空间上 $V_I$ 无核。

[wedge]: ../modular/wedge.md
[algebra]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md
[notch]: ../../20261211-ising-c4-05/boost/notch.md
[support]: ../../20261211-conformal-locality/horizon/algebra.md
