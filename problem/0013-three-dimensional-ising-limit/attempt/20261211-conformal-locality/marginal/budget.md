# 两方向预算内的每档空间角频都要留量

Lacia。沿用[远参考单磁 (1)–(2)](far.md)的磁权直积分、$0<\alpha\le\delta<1/4$ 及候选前提。另用 12 [上谱三角不等式 (1)](../../20261212-ising-12-scale-flow/cone/triangle.md)、[单面稠密性 (1)](../../20261212-ising-12-scale-flow/sharp.md)、[单纵站 (1)–(4)](../disk/one.md)及其候选输入。这里不假设投影 $Q_+$ 和 $Q_-$ 对易。区别于[角速率稿](velocity.md)，本页直接处理有限项上所有转角，不先求极限生成元。

## 测试

写 $a,b,k$ 是适配标架动量，$2ab=M^2+k^2$，$E=(a+b)/\sqrt2$，$Y=i\partial_k$，$Q_+=b(Y^2+\Lambda^2)$，$Q_-$ 对应反向零轴。角度 $\theta$ 的实验室空间旋转记作 $U_\theta=e^{i\theta J_{\rm lab}}$。这里 $J_{\rm lab}$ 是绕时间轴的角动量。取固定非零 $\psi\in C_c^\infty((0,\infty))$，令
$$
       B_n=\psi(E)b_n,\qquad E_0=(k^2/(2b)+b)/\sqrt2 .
$$
$b_n$ 是远参考稿的内部波，外变量上取常数。它在静止自旋零行，所以 $U_\theta B_n=B_n$。其普通范数可发散。对任意固定 $\delta<s<1/2$，
$$
   \boxed{\begin{aligned}
      \|B_n-\psi(E_0)b_n\| &\longrightarrow 0 ,\\
      \|\mathbf1_{\sqrt{Q_+}\le R} B_n\|
                  &\le C R^\alpha+\eta_n R^s\qquad(R\ge1),
                                  \qquad\eta_n\to0 .
   \end{aligned}}                                                    \tag{1}
$$

证明。第一式在每枚质量上按 $db\,dk/b$ 积分。两项任一非零时 $b\le C,\ |k|\le C\sqrt b$，差的模至多 $C\min(1,M^2/b)$。平方积分至多 $C\min(1,M)$，被 $C M^{2s}$ 控制。用远参考稿 $\|M^s b_n\|\to0$ 即得。第二式中可把 $Q_+$ 的窗放宽到 $\Lambda\le R/\sqrt b$。在每个固定 $b$ 上用
$$
       \|\mathbf1_{\Lambda\le L}b_n\|
                  \le (2\alpha)^{-1/2} L^\alpha+o(1)(1+L)^s
                                      \qquad(L>0)
$$
且 $o(1)$ 对 $L$ 一致。现在按同一外带积分，$s<1/2$ 给小 $b$ 的可积性。这说明 (1)。

## 低频窗

设 $A\ge1$ 固定，$L_n\ge1$，且有单位球内的物理向量 $z_n$ 满足
$$
       \mathbf1_{\sqrt{Q_+}\le A} z_n
         =\mathbf1_{\sqrt{Q_-}\le L_n} z_n=z_n,\qquad
             |\langle z_n,B_n\rangle|\ge c>0 .
$$
则每个 $1\le D\le L_n$ 有
$$
 \boxed{\begin{split}
      \|\mathbf1_{|J_{\rm lab}|\le D}z_n\|
          +\sum_{j=0}^\infty C_m 2^{-jm}
                          \|\mathbf1_{|J_{\rm lab}|\le 2^{j+1}D}z_n\|
       &\ge \frac{c'}{(L_n/D)^\alpha+\eta_n (L_n/D)^s},\\
          \|\mathbf1_{J_{\rm lab}=0}z_n\|
       &\ge \frac{c'}{L_n^\alpha+\eta_n L_n^s}.
 \end{split}}                                                       \tag{2}
$$
$m$ 可取任意固定正整数，$c'>0$ 与 $L_n,D$ 无关，允许在 (1) 的 $\eta_n$ 前乘一个固定倍数。

确实在 $|\theta|\le 1/D$，上谱三角不等式给
$$
     \operatorname{supp}_{\sqrt{Q_+}} U_\theta z_n
                        \subset [0,A+L_n/(2D)] .
$$
真实转角在二重覆盖上为半角。取非负实光滑概率窗 $\chi$ 支在 $[-1,1]$，对 $U_\theta z_n$ 以 $D\chi(D\theta)$ 平均，不改与 $B_n$ 的配对。平均向量范数的下盖由 (1) 得出，上盖按 $J_{\rm lab}$ 的二幂带用 $\widehat\chi$ 的快降，得到首式。全圆平均用 $A+L_n$ 即给次式。因而若有 $D_n/L_n\to0$ 且对某个 $\gamma>\delta$ 在 $D_n\le D\le L_n$ 都有
$$
             \|\mathbf1_{|J_{\rm lab}|\le D}z_n\|
                                \le C(D/L_n)^\gamma ,
                                                                    \tag{3}
$$
则矛盾。选 $\delta<s<\min(\gamma,1/2)$ 及 $m>\gamma$，在 (2) 取 $D=D_n$ 即可。

## 偏心纵站

取任意 $N_n\to\infty$，固定自由超滤。用[单纵站 (1)–(3)](../disk/one.md)的试腿 $If$ 与完整纵读数 $\widetilde\rho$，令 $P$ 为其中纵点位于某个 Borel 集 $Z\subset[-\infty,\infty]\setminus\{0\}$ 的事件投影。若 $P I\ne0$，可取 $r>0$ 使
$$
            h=P I\mathbf1_{[0,r]}\ne0 .
$$
这是因为 $P$ 与长度谱强对易。可取固定普通外波 $z$ 支在 $b$ 正紧带及 $Y$ 有界带，使 $\langle z,\psi(E_0)\rangle\ne0$。则存在上述 $z_n$，满足 (2)、$[z_n]=c_1 z h$，其中 $c_1>0$ 为固定归一常数。另有
$$
   \boxed{\qquad
         \lim_\omega\|\mathbf1_{|J_{\rm lab}|\le C N_n} z_n\|=0
                    \quad(C<\infty),\qquad
                        L_n/N_n\to_\omega\infty .
          \qquad}                                                   \tag{4}
$$

先取 $h$ 的有界代表并截到 $\Lambda\le r+1$，可在普通范数保持超积向量。乘 $z$ 后得到固定 $\sqrt{Q_+}<A$ 的支撑，$A$ 充分大。由 (1) 与 $P$ 的投影关系，对 $B_n$ 的配对趋于非零的 $\langle z,\psi(E_0)\rangle\|h\|^2$，此处取超滤极限。用 12 单面稠密性，在原项各取普通误差 $1/n$ 的共同预算逼近，第一预算不变，第二预算任取所需的有限值。共同预算的稠密性在直积分上也成立。事实上可只取整数第二预算，有限个可测投影之交由两投影交替乘积极限表示，再作可数递增闭包，与纤维直积分交换。近似的配对误差用 (1) 的固定 $A$ 窗控制。作固定归一、取超滤中的事件即可。并不要求 $L_n$ 有预定增长率。

说明 (4)。在 $|MS|/N_n$ 上端紧的内部超积部分，[剪切 (4)](../disk/radon.md#去掉外变量)的有限纵测度保留横边际。更准确地说，把 $\eta$ 取在该部分、$h$ 在质量和长度都紧的部分。两端测度在整个能量紧空间上对易且正。对有限横窗 $f\ge0$，有限纵位读数在 $\eta$ 上与原 $H_f$ 相等，因而端点余量消去 $\eta$。在 $h$ 上，有限横边际的总量为 $b$，对远横窗的谱质量可由原长度紧性控制。由此若 $Z$ 只含无穷端点，$z h$ 已与角速率紧部分正交。

若 $Z$ 在有限非零轴上，先取其紧子片，后以谱逼近。将 $h$ 投到角速率紧部分。该部分由剪切稿约化有限横窗及有限纵读数，故投影后仍见概率总量一、单个非零纵点、有限横一阶矩为零。后一项只须用紧横窗表达为共同谱上的事件，例如以 $\mu(x\gamma(x/R))$ 的整数 $R\to\infty$ 极限读取。在投影前由 $\Lambda$ 紧性成立。因而如[单纵站稿 (4)](../disk/one.md#角速率紧时的额外信息)，经 $e^{itT}$ 后横均值在该事件上非零，$t\ne0$ 时与原波正交，违反角速率紧部分的强连续性。故投影为零。也可直接在实验室普通外波张量部分作此证明，用 $\widetilde\rho_0(F)/b$ 和 $x=y-Y$，各角速率紧的内部投影都与 $b,Y$ 强对易。

所以任一固定 $C$ 的 $|MS|\le C N_n$ 投影消去 $h$。这也消去 $|J_{\rm lab}|\le C N_n$。具体可先取 $z(b,k)$ 光滑紧支，质量截到 $M\le D_0$，两步均只花任意小的普通误差。对 $U_\theta$ 用[07 换轴相位](../../20261211-ising-c4-07-radial-comparison/commutator/low.md#旋转的窄角平均)。在 $\theta=t/N_n,\ |t|\le T_0$ 时，输出外波在固定紧片，$b$ 离零，一阶相位导数模至少 $c |MS|/N_n$，二阶导数模至多 $C_{T_0}|MS|/N_n^2$。用紧支光滑角窗在 $t$ 上平均，按相位分部一次消去全部输出，先在 $|MS|/N_n$ 大于固定阈值的部分使用，再送阈值到无穷。取足够窄的概率角窗，使其 Fourier 变换在 $[-C,C]$ 上模至少 $1/2$，即得 (4) 首式。最后若 $L_n/N_n$ 有沿超滤的共同上盖，在 (2) 用 $D=N_n$ 或 $D=L_n$ 较小者，左侧按首式和支配收敛趋零，矛盾。

**边界。** 对偏心纵站，(4) 允许取 $D_n=N_n$，而 (2) 排除 (3)。因此所有共同预算逼近必须在 $N_n$ 以上保留慢衰减的低角累积。尚未把相同向量的纵读数和角累积做定量比较。只有 $L_n/N_n\to\infty$ 和无速率的 (4) 首式可以同时成立。
