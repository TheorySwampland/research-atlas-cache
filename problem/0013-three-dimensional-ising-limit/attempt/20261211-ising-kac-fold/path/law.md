# 任意阶互离取样的精确剖面律

固定一条实际磁切线。用[一次位置重复 (1)–(5)](gram.md)、[任意阶分离导数 (1)–(9)](power.md)及本端[两位置 (1)–(5)][boost]的候选输入。这里证明[取样稿](sample.md)的 (1) 对所有固定有限阶成立，也识别新位置与自身重复的质量。证明只需一阶、二阶的起始律。允许光向位置剖面有任意原子。

## 结论

记 $\mathcal O_m$ 为 $m$ 份真面位置两两不同的开集，标签集为 $S$。$\lambda_0$ 是交换谱中的一份光向位置概率 $\lambda$ 放在推进坐标为零的直线上。固定输入 $\psi$ 在 $A$ 的有界谱段，$u=B_\epsilon^*\psi$，$\tau=\sqrt2\epsilon$。则每个固定 $m\ge1$、每个 $F\in C_c(\mathcal O_m)$ 有
$$
 \boxed{\qquad
  \lim_{\epsilon\to0}\tau^m E_\pi\int F\, |C_Su|^2 dM_S
      =\left\langle b^{m/2}\psi,
          \left(\int F\,d\lambda_0^{\otimes m}\right)b^{m/2}\psi
        \right\rangle .
 \qquad}                                                           \tag{1}
$$
$C_S$ 在预测上取 $m$ 个短磁根与该预测外端的归一条件累积量，在能带上取[弱导数版本 (1)、(6)](tensor.md)。右边在**同一个**光向位置剖面上独立取 $m$ 次。因为 $F$ 支在互离区域，(1) 本身不读取重复位置。

进一步，取实光滑紧支 $f$ 与 $Y$ 的全部旧位置片互离，$h(Y)\ge0$ 连续紧支在这些片的积内。写 $H_f=bG_f$，$G_f=\int f\,d\lambda_0$，$E_R=\mathbf1_{[0,R]}(A)$。则
$$
 \boxed{\begin{split}
  \lim_{R\to\infty}\limsup_{\epsilon\to0}
     \tau^m E_\pi\!\int h(Y)
      \left| C_S(\tau L_f u)-
                     C_S(B_\epsilon^* E_R H_f\psi)\right|^2 dM_S =0.
 \end{split}}                                                      \tag{2}
$$
因而可在 (1) 中把 $u$ 换成 $\tau L_f u$，右边把 $\psi$ 换成 $H_f\psi$，位置测试限在上述互离片。其两份 $f$ 对应**允许彼此重合**的两次新增取样。这一结论没有对所有 $m+2$ 个位置的完全对角线作记录导数解释。

## 剖面给出的比较测度

用[一次重复稿](gram.md)的 $\mathcal H,\mathcal H_{\rm c}$、$P_j,D_j^{\phi,i},Z_j,W_s$。以下先取 $\phi\in\mathcal H_{\rm c}$。用 $\mathbb E_\phi$ 表示在 $b,\lambda_0$ 的共同谱上用 $\phi$ 的谱测度积分，总质量为 $\|\phi\|^2$。令
$$
 \begin{aligned}
     dP_j^{*,\phi}(Y)
         &=\mathbb E_\phi\left[
                 \mathbf1_{\mathcal O_j}(Y)\prod_{i=1}^j\lambda_0(dY_i)\right],\\
     dD_j^{*,\phi,i}(Y)
         &=\mathbb E_\phi\left[
                 \mathbf1_{\mathcal O_j}(Y)
                   \lambda_0(\{Y_i\})\prod_{l=1}^j\lambda_0(dY_l)\right].
 \end{aligned}                                                     \tag{3}
$$
$D_j^{*,\phi}=D_j^{*,\phi,j}$。这些测度可以先对每份谱上的概率作乘积，再限制到 Borel 的等同位置事件，故包含任意位置原子。显然
$$
          (\operatorname{pr}_j)_*P_{j+1}^{*,\phi}
                        +\sum_{i=1}^j D_j^{*,\phi,i}=P_j^{*,\phi}.
                                                                    \tag{4}
$$
固定 $j$ 份互异位置后，新增位置要么避开它们，要么恰等于其中唯一的一枚。各 $P_j^*$ 经极化都是 $\mathcal H$ 上的有界正算子值测度。

由[两位置稿 (1)–(3)][boost]或[取样稿 (1)](sample.md)，归一化后 $P_j=P_j^*$ 对 $j=1,2$ 已知。现设 $j\ge2$，$P_{j-1}=P_{j-1}^*$ 和 $P_j=P_j^*$ **在整个 $\mathcal H$ 上**成立。证明 $P_{j+1}=P_{j+1}^*$。所取子列始终满足[一次重复稿](gram.md)的结论。$P$ 的子列同时用于各槽，$D$ 的存在只需再依固定 $\phi$ 取子列。

## 平方比较

写 $s=j-1$，$Y$ 为这 $s$ 份旧位置。$F(Y,x)=\sum_l p_l(Y)f_l(x)$ 为[一次重复稿](gram.md)允许的实有限和，$\mathcal B_s^\phi$ 是其 (3) 第二行的极限实型。令
$$
 \begin{split}
 \mathcal B_s^{*,\phi}(F,F)
     &=\mathbb E_\phi\int_{\mathcal O_s}
       \left|\int F(Y,x)\lambda_0(dx)\right|^2
                                            \lambda_0^{\otimes s}(dY)\\
     &=\int_{\mathcal O_{s+2}}F(Y,x)F(Y,z)\,dP_{s+2}^{*,\phi}
                  +\int_{\mathcal O_{s+1}}F(Y,x)^2\,dD_{s+1}^{*,\phi}.
 \end{split}
$$
其中 $F$ 在新位置碰到旧位置时补零。成立
$$
 \boxed{\qquad
             \mathcal B_s^\phi(F,F)\ge \mathcal B_s^{*,\phi}(F,F).
 \qquad}                                                          \tag{5}
$$
取 $\psi_l\in\mathcal H_{\rm c}$，写 $U_\epsilon=\sum_l p_l Z_s\psi_l$。在
$$
          0\le\|W_s(F)\phi-U_\epsilon\|^2
$$
中，$U_\epsilon$ 自身平方的极限由 $P_s=P_s^*$ 给出，混合项的极限由[一次重复稿 (3)](gram.md)首行及 $P_{s+1}=P_{s+1}^*$ 给出。取完极限后令各 $\psi_l$ 在普通二次空间趋于 $G_{f_l}\phi$，两类配对都连续，因为各个 $P_i$ 总量至多一。于是自配对及混合配对各自都给 $\mathcal B_s^{*,\phi}(F,F)$。在混合配对中，$f_l$ 的积分允许写成整份 $G_{f_l}$，由于 $p_l$ 非零时其新位置与旧片互离。这就证明 (5)。

两型都由 $\int F^2dP_j^\phi$ 上盖，第一型用[一次重复稿 (4)](gram.md)，第二型用条件 Cauchy 及 $P_j^\phi=P_j^{*,\phi}$。故 (5) 对实 $L^2(P_j^\phi)$ 全体成立。特别可以在 $\mathcal O_j$ 上直接用常数一，理解成有限分离和的二次逼近；没有把常数一当作一枚与所有旧位置互离的紧支窗。

## 重复质量和总边际

将 (5) 用于 $F(Y,x)\mathbf1_{Q_l}(x)$，对一份新位置的细网格求和。与[一次重复稿一次重复的测度](gram.md#一次重复的测度)相同，两侧在 $x\ne z$ 的项在网格直径趋零时都趋零。因此
$$
                          D_j^\phi\ge D_j^{*,\phi}.                 \tag{6}
$$
记 $t_i=P_i^\phi(\mathcal O_i)$，$d_j=D_j^\phi(\mathcal O_j)$，带星的量同理。由 (5) 取 $F=1$，并把[一次重复稿 (2)](gram.md)和 (4) 取总量，得到
$$
        t_{j+1}+d_j\ge t_{j+1}^*+d_j^*,\qquad
        t_{j+1}+j d_j\le t_j=t_j^*=t_{j+1}^*+j d_j^* .
$$
相减给 $(j-1)(d_j-d_j^*)\le0$。因 $j\ge2$，结合 (6)，必有 $d_j=d_j^*$、$t_{j+1}=t_{j+1}^*$。由支配且总量相等，(6) 是测度等号，同样[一次重复稿 (2)](gram.md)是测度等号。特别
$$
         D_j^{\phi,i}=D_j^{*,\phi,i},\qquad
           (\operatorname{pr}_j)_*(P_{j+1}^\phi-P_{j+1}^{*,\phi})=0 .
                                                                    \tag{7}
$$
$j=1$ 的重复测度若单独需要，可直接用 $W_0(f)\phi=\tau L_f u_2(\phi)$ 的强推进极限配对和 $P_2=P_2^*$，结果仍为 (3)。

## 剩余的协方差

记 $\Delta=P_{j+1}^\phi-P_{j+1}^{*,\phi}$。它是有限实有号测度，关于全部 $j+1$ 个位置对称，任意删去一枚的边际均为零。此时 (5) 和 (7) 给出
$$
          \int F(Y,x)F(Y,z)\,d\Delta(Y,x,z)\ge0 .
$$
任取实有界 Borel 窗 $f(x)$，再以任意旧位置 Borel 事件 $B$ 取 $F(Y,x)=\mathbf1_B(Y) f(x)$，在 $\mathcal O_j$ 上使用。于是旧位置上的有号测度
$$
         B\longmapsto \int \mathbf1_B(Y) f(x) f(z)\,d\Delta(Y,x,z)
$$
是非负的。由于 $s=j-1\ge1$，可以删掉一枚旧位置，按零边际该测度总量为零。因此各 $B$ 的值都为零。对 $f$ 极化并用 $x,z$ 交换对称性，得到 $\int \mathbf1_B(Y) f(x)g(z)\,d\Delta=0$ 对所有实有界窗成立。矩形决定测度，故 $\Delta=0$。

对每个 $\phi\in\mathcal H_{\rm c}$ 都可用此推导，极化和稠密性给 $P_{j+1}=P_{j+1}^*$ 在整个 $\mathcal H$ 上成立。归纳完成。每条起始子列有同样的局部弱聚点，故沿全 $\epsilon\downarrow0$ 收敛。在 (5) 的比较中两型已经完全相等，(3) 的重复质量也已唯一确定。

## 返回真面及图逼近

对 $\psi\in\mathcal H_{\rm c}$ 取 $\phi=b^{m/2}\psi$，即得 (1)。取 $s=m,\ \phi=b^{(m+2)/2}\psi$。上面的平方比较对 $F=p f$ 的余量趋零，具体取 $\psi_1=E_R G_f\phi$。因为 $G_f$ 与 $b$ 对易，$\psi_1$ 仍在 $\mathcal H_{\rm c}$；先取推进极限再令 $R\to\infty$，得到
$$
      \lim_{R\to\infty}\limsup_{\epsilon\to0}
                   \|W_m(p f)\phi-p Z_m(E_R G_f\phi)\|=0 .
$$
用[任意阶上盖 (2)](power.md)去掉 $2R_{f,S}$，代入 $p=\sqrt h$ 即得 (2)。对每份支在 $\mathcal O_{m+1}$ 的实有限和，同样的逼近可同时按项使用。上述论证可先对任意带有所有所需 Gram 极限的子列进行。因配对值都已确定，原族的上极限给同一结论。

再让原始 $\psi$ 只在固定 $A$ 能带上，不要求 $b$ 有正下界。将其按 $b\ge1/L$ 截断。对原输入，(1) 左端的局部二次向量及 (2) 第一槽在该 $A$ 能带有一致上盖，由[任意阶上盖 (1)–(2)](power.md)。在 $b=0$ 的分量上 $E_\epsilon=\epsilon^2 a$，故搬回的输入落在 $A\le1$ 内，乘 $\tau^{m/2}$ 后两项都消失。对 (2) 第二槽，每个固定 $R$ 已可用 (1)，随后 $R\to\infty$ 的极限由 $b^{m/2} H_f\psi$ 控制，亦可用来撤掉 $b$ 的小端截断。故 (1)–(2) 对所述输入成立。

还有一项无穷远推论。原位置带 $h_S$ 固定，最后一个位置取离各片正距的有界连续窗，允许无紧支，则 (1) 对这一乘积测试仍成立。确实在[一次重复稿末节](gram.md)只有 $f_0$ 正项曾用无穷远截断取下极限。现在总式及各局部项都取等号，故这一项也有全量收敛。取 $f_i$ 不碰最后一位置的支撑，使 $f_0$ 在该处为一，得到所需位置测度的紧性。一般有界连续窗由紧截断即可。

[boost]: ../mirror/boost.md
