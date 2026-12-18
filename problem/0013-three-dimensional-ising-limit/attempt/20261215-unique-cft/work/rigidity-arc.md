# 沿一参数固定弧只插入一份密度

采用[有限环谱](rigidity-null.md)、[一次标记](rigidity-mark.md)、[分离核](rigidity-profile.md)与[外部估计](rigidity-far.md)。在这一页把有限环取为 $\mathbb C[t]/(t^{n+1})$，也可用实数。$q(t)$ 为一条以 $q_*$ 为常数项的有限阶弧，$Tq=q\bmod t^{n+1}$。**微分后的公式均在 $\mathbb C[t]/(t^n)$ 中理解**。记倍率 $B$，后验算子 $R$，输出校准的增益为 $\lambda$。

## 密度和空间尾

取 $\dot q=[V]$ 的指数局域密度，用同一有限群平均使 $V$ 翻号偶、立方不变，减常数使 $\ell V=0$。记 $E$ 为翻号偶、立方不变的能量三空间，$M=M_3|_E$，$L=\operatorname{pr}_E L_3$，$C=C_3|_E$。则

$$
      L_d V=0\ (d<3),\qquad w=LV,\qquad B^3 Cw=w.                    \tag{1}
$$

确实，对每个 $0<d\le3$，取 $L_d$ 输出的翻号偶、立方不变部分。[平移多项式 (3)](rigidity-mark.md)中，次数 $j$ 的系数由能量 $e=d-j$ 的读出决定。为见它在整个有限环也如此，若 $Y R=B^j C_d Y$，且 $Y$ 消去 $\mathcal N_q$，减去 $Y M_e L_e$ 后仍满足此式并消去 $M_e$，首个非零层就与该稿 (3) 后的基点分解矛盾。若 $e=0$，正次数项作用在常数一上为零，故也消失。其它正次数由[同稿低能条件](rigidity-mark.md#能量三的对称方向)消失，使用的是翻号偶反演奇能级全部严格大于二、翻号偶非真空能级全部严格大于一。故同稿 (1) 实际上对每个这样的 $d$ 都成立，$B^3 C_d$ 的常数项为 $B^{3-d}$。而 $DT(q)\dot q=\dot q$，所以 $d<3$ 的非真空系数必为零。$V$ 对称，故各 $L_d V$ 已在所取部分内。真空由中心化消去。

令 $I_B$ 为中心粗胞的细中心集。记 $g_z$ 为第 $z$ 个粗字母报告的对数概率沿 $\dot\lambda$ 的导数，这是给定全部细字母后的报告核的导数。设

$$
 \begin{aligned}
   U_z(J)&=E[J(A)g_z(A,B)\mid B],\qquad I=U_0(1),\\
       V'&= R\!\left(\sum_{s\in I_B}\tau_s V\right)+I.
 \end{aligned}
$$

条件期望先指邻近实参数的解析计算，再取弧的系数。$U_z(J)$ 在第 $z$ 胞重抽后为零，因报告概率之和恒为一。故 $L U_z(J)=\ell U_z(J)=0$。由[一次微分 (6)](rigidity-mark.md)，$[V']=[V]$。又 $\ell V'=0$。

给任意快速局域 $J$，有

$$
 \begin{split}
  \dot R\,J
   ={}&\sum_{z,s}\big[R(J\,\tau_{Bz+s}V)
                      -(RJ)\,\tau_z R(\tau_s V)\big]\\
      &+\sum_z\big[U_z(J)-(RJ)\,\tau_z I\big] .                     \tag{2}
 \end{split}
$$

$\dot R$ 只微分算子。每一方括号是给定粗表后的条件协方差。先对有限盒用指数权和报告似然直接微分，得有限和。按[分离乘法 (2)](rigidity-profile.md)的隐藏区比较，固定 $J$ 时每一括号在任意指定半范数中随 $|z|$ 任意幂下降，有限盒内同样成立。增益项可在该证明中将一枚局部粗字母及有界的细字母报告分数同时纳入测试。在固定倍率下它有固定有限支撑和共同正的基准分母。细作用先截断，支撑走出分隔带的部分用指数尾。故可以逐阶取极限，得到 (2)。对 $J$ 的快速局域延拓用先截在 $|z|/4$ 再估计尾的同一方法，给每个既定负幂和输出半范数只需有限个输入半范数。

## 密度之差

令 $W=V'-V$。它是中心化的指数局域密度，$[W]=0$。有指数局域 $Z_j$，使

$$
                    W=\sum_{j=1}^3(\tau_{e_j}-1)Z_j .              \tag{3}
$$

取展开的每一项 $W_P$，在其支撑内按字典序从基准字母逐点赋值，令在 $u$ 的改变移回原点为 $W_{P,u}$。则 $W_P$ 减去其基准值为 $\sum_{u\in P}\tau_u W_{P,u}$。对所有 $P,u$ 求和时，$\sum W_{P,u}=0$，这是 $[W]=0$ 在负字典序一侧取原表、正侧取基准表时的原点改变。故 $W$ 减去常数是 $\sum(\tau_u-1) W_{P,u}$。把每条位移分到坐标单位步上，代价至多多项式乘原指数权。常数由 $\ell$ 平移不变与中心化消去。可使 $Z_j$ 都中心化且翻号偶。

以 $\mathcal P$ 表空间反演。把 (3) 和反演式平均，得

$$
 W=\tfrac12\sum_j(\tau_{e_j}-1)
       \big[Z_j-\mathcal P Z_j+(1-\tau_{-e_j})\mathcal P Z_j\big].    \tag{4}
$$

方括号中首差为反演奇，故其最低可能的基点能级严格大于二。第二份的 $\mathcal P Z_j$ 已中心化，最低能级严格大于一。上述断言在有限环中仍成立，因为 $L_d$ 等变。

## 全部期望的一阶响应

对 $J$ 不随参数变动时，

$$
                         \dot\ell(J)=\sum_u\ell(J\,\tau_u V).        \tag{5}
$$

右侧记为 $\mathcal A(J)$，由[远部 (3)](rigidity-far.md)及 (1) 绝对收敛，给快速局域空间上的连续线性泛函。由 (2)、$\ell R=\ell$ 和 $U_z(J)$ 的零均值，

$$
                  \ell(\dot R J)=\mathcal A(J)
                            -\sum_z\ell((RJ)\,\tau_z V').
$$

为避免在求和前拆开不收敛的项，可先给全部 $z$ 同乘 $\chi(z/r)$，其中 $\chi$ 为紧支光滑径向函数，在单位球内恒一，再令 $r\to\infty$。第一项由绝对收敛。末项可将 $V'$ 改为 $V$，由 (3) 把一次差分移到 $\chi$，只付 $O(r^2)$ 乘 $O(r^{-2d_*+\delta})$，$d_*>1$ 是偶非真空能量下界，见[远部 (3)](rigidity-far.md)。故 $\ell\dot R=\mathcal A-\mathcal A R$。另一方面 $\ell R=\ell$ 微分给 $\ell\dot R=\dot\ell-\dot\ell R$。两泛函之差消去常数，逐层都是 $R_*$ 的左不动泛函。按[后验商收缩](rigidity-posterior.md#模常数收缩)在指数空间内先得它为零，该空间连续嵌入快速局域空间且稠密，所以在全空间为零。证毕。$J$ 若依赖 $t$，还需加上 $\ell(\dot J)$。

## 局部标记的一阶响应

保留同一 $\chi$，定义

$$
   \nabla_r J=\dot J+\sum_u\chi(u/r)J\,\tau_u V,\qquad
                           P(r)=L\,\nabla_r M .                     \tag{6}
$$

$\nabla_r$ 只是此处的带截断参数微分。对取值在 $\mathcal N_q$ 的 $J(t)$，$L\nabla_r J$ 任意幂趋零。取 $\Lambda=Q_{\lfloor r/10\rfloor}$。$P_\Lambda J=\gamma_q^\Lambda J$ 在全部半范数按任意幂快降，逐阶微分也如此。微分有限盒条件方程，

$$
  \partial_t(P_\Lambda J)
    =P_\Lambda\left(\dot J+\sum_{(u+P)\cap\Lambda\ne\varnothing}
                                      J\,\tau_u V_P\right)
      -(P_\Lambda J)P_\Lambda\left(
              \sum_{(u+P)\cap\Lambda\ne\varnothing}\tau_u V_P\right).
$$

$V_P$ 为 $\dot q$ 的密度展开，可含中心化常数，因为常数自动相消。末项快降。将首项中的和换成 (6) 的截断，原来支撑交 $\Lambda$ 而截断非一的部分有指数尾。原来不交 $\Lambda$ 的部分由条件期望提出来，只乘 $P_\Lambda J$，仍快降。最后 $L P_\Lambda=L$，得所需结论。

**局部标记公式。** 当 $r\to\infty$，

$$
                           \dot C=C P(Br)-P(r)C+o(1).              \tag{7}
$$

先算 $L\nabla_r(RJ)-C L\nabla_{Br}J$。用 (2)，并以 $\chi((Bz+s)/(Br))$ 截第一行的括号，以 $\chi(z/r)$ 截第二行的括号，均只损任意负幂。用 $LR=CL$、$LU_z(J)=0$，剩下

$$
 \begin{split}
 &\sum_z\chi(z/r)L\big((RJ)\,\tau_z(V-V')\big)\\
 &\quad+\sum_{z,s}\big[\chi(z/r)-\chi((z+s/B)/r)\big]\,
                  L\big((RJ)\,\tau_z R(\tau_s V)\big)
                         +O_N(r^{-N}).                             \tag{8}
 \end{split}
$$

现取 $J=M$ 的任一向量槽。$RM=MC+N$，$N\in\mathcal N_q$。在第一行用 (4) 把全部差分移给 $\chi$，只剩半径与 $r$ 同阶的项。第二行本来只在此环带。此时 $N$ 的贡献任意幂趋零，按[前页分离乘法后的说明](rigidity-profile.md#分离乘法)。对 $MC$ 的配对，一次差分给 $O(r^{-1})$，其余用[远部 (4)](rigidity-far.md)于 $f=a=3$，对反演奇的 $Z_j-\mathcal PZ_j$ 给 $O(r^{-2-\eta})$，其中 $\eta>0$。二次差分给 $O(r^{-2})$，居中偶读数给 $O(r^{-1-\eta})$。故第一行总和趋零。

第二行将权之差作一次 Taylor，$r^{-1}$ 项所乘的是 $\sum_{s\in I_B} s_j R(\tau_s V)$，它翻号偶、空间反演奇，因 $I_B$ 对称，$R$ 保持这份对称。$r^{-2}$ 余项逐份乘的 $R(\tau_s V)$ 都居中且翻号偶。与第一行相同的估计给趋零。因此 (8) 趋零。又

$$
           L\nabla_r(RM)=L\nabla_r(M C+N)=P(r)C+\dot C+o(1)
$$

用 $LM=1$ 与本节对 $N$ 的微分估计即得 (7)。

公式 (7) 涉及一枚标记的近区，未把两个标记的和式拆成未经证明的各自伸缩律。它将在多点 Ward 推导中固定每一条腿的矩阵，包括普通两点伸缩式自身不能决定的反对称部分。
