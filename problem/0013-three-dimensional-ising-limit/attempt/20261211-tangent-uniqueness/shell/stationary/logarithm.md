# 物理一步的算子对数与整面单站热浴

固定题定原格。采用 c4-05 的[整面热浴稿][layer]所用输入，特别是实场二点比较及自由半空间贴壁二点可和性。另用[普通热浴速率稿 (2) 后的型核论证][core]和主端[整面预测与传递][transfer]。证明是在[报告稿 (4)–(6)](channel.md)的矩阵计算上再用一次反向比较，此处等大的两端表可逆。没有假设连续时间的物理传递本来就保持正函数。

## 结论

$T$ 是无限自由态上相邻格层的预测算子，在整层磁记录二次空间 $L^2(\pi)$ 自伴且 $0\le T\le I$。$L$ 是该层边际的速率一单站热浴，取全部单站方差和有限的最大型域。则 $T$ 单射，且有完整的型序
$$
             \boxed{\qquad cL\ \preceq\ -\log T\ \preceq\ CL .\qquad}             \tag{1}
$$
具体地，两边平方根的型域相同，二次型由固定正倍数双向比较。该结论对有限横截面自由边、纵向无限的柱也成立，常数相同。与[整面热浴稿 (1)][layer]的 $L/(1+L)$ 和 $1-T^2$ 相比，(1) 在高能端没有截在一。

## 竖键的连续分解

先取有限横截面 $\Lambda$，全表配以公平自旋乘积概率 $b$。令 $D_i$ 为减去只在第 $i$ 站的公平平均，$D=\sum_i D_i$，$P_s=e^{-sD}$。其相对 $b$ 的核为 $\prod_i(1+e^{-s}x_i y_i)$。取 $S=-\log\tanh\beta_c$，$V(x)$ 为层内所有键的 $\beta_c x_i x_j$ 之和。令 $\lambda,v$ 为对称正矩阵 $R=e^{V/2}P_S e^{V/2}$ 的最大本征值及正本征函数，$\|v\|_{L^2(b)}=1$。真实层边际和预测为
$$
             d\pi_\Lambda=v^2 db,\qquad
              T_\Lambda f=\lambda^{-1}v^{-1} R(vf) .
$$
确实 $P_S$ 与纵向整层键权只差一个常数，纵向两端送远取最大本征投影。定义
$$
       h_0=\lambda^{-1/2}e^{V/2}v,\qquad h_s=P_s h_0 .
$$
于是 $h_S=\lambda^{1/2}e^{-V/2}v$，$h_0h_S=v^2$。在 $[0,S]$ 上按 $P_s$ 走的独立翻号过程用起终两份 $h_0$ 重权，其两端就是实际相邻格层的联合表。中间时刻 $s$ 的边际及对起点读数的预测为
$$
   d\pi_s=H J\,db,\qquad
   H=h_s,\quad J=h_{S-s},\qquad
   B_s F=H^{-1}P_s(h_0 F).
                                                                    \tag{2}
$$
记 $X(s)=B_s^*B_s$，内积按固定输入律 $\pi_\Lambda$ 及输出律 $\pi_s$ 计算。$B_s$ 在有限表上可逆，$X(0)=I$，$X(S)=T_\Lambda^2$。

## 中间密度的两站界

写 $K(i,j)$ 为自由半空间边界层二点，$\sup_i\sum_j K(i,j)<\infty$，见[整面热浴稿 (1)][layer]。给定其余报告，对 $h_s$ 有
$$
 \begin{aligned}
   c_0&\le h_s(x^i)/h_s(x)\le C_0,\\
   \left|\log\frac{h_s(x^{ij})h_s(x)}{h_s(x^i)h_s(x^j)}\right|
                         &\le C_0 K(i,j) \qquad(i\ne j).             \tag{3}
 \end{aligned}
$$
上标表翻号。上盖对 $0\le s\le S$ 和有限截面一致。

为证此式，$h_0$ 除去总因子后正是自由半柱顶层的全表权。在半柱顶部只有一份向下的传递，顶层的层内键取全份，故顶层权与 $e^{V/2}v$ 成比例。固定 $i,j$ 外的报告 $x_k$ 后，在顶层 $k\ne i,j$ 处乘 $1+e^{-s}x_k y_k$，只增加实场，$s=0$ 取钉扎极限。未给出的两枚站仍有统一有限能，四表各项有固定正下界。协方差由实场比较及补图上盖于 $K(i,j)$。再在 $i,j$ 用公平翻号核 $P_s$ 输出，四表正下界仍有，协方差乘 $e^{-2s}$。这份输出表正比于 $h_s$ 在两枚坐标的四个值。二元表的行列式等于相应正号指示量的协方差，配合四项正下界得 (3)。单站界同理。这里没有用中间层律 $HJ$ 自身的未给定二点可和性。

## 中间的预测速度

记 $Q_{H,i}g=H^{-1}[D_i(Hg)-gD_iH]$，$Q_H=\sum_i Q_{H,i}$，$J$ 同理。置
$$
    m_i=J^{-1}D_i J-H^{-1}D_i H,\qquad m=\sum_i m_i,\qquad
    N_i=Q_{H,i}+Q_{J,i},\qquad N=\sum_i N_i .
$$
$g=B_sF$ 有 $g'=-Q_Hg$，密度导数为 $m HJ$。按 $\pi_s$ 取伴随有 $Q_{H,i}^*=Q_{J,i}+m_i$，$N_i$ 自伴且灭常数。因此
$$
  -X'=B_s^* N B_s,\qquad
  \langle g,N g\rangle_{\pi_s}\asymp
      \sum_i E_{\pi_s}\operatorname{Var}_{\pi_s}(g\mid x_{-i}).      \tag{4}
$$
确实 $Q_{H,i}g=H(x^i)(g(x)-g(x^i))/(2H(x))$，$J$ 同式。按 (3) 该二值率和条件表的两项都有一致正上下界，给 (4) 的双向比较。

有如下二阶余项估计
$$
      \boxed{\quad
       -C_1(-X')\preceq X''-X'X^{-1}X'\preceq C_1(-X') .
          \quad}                                                     \tag{5}
$$
因 $B_s$ 可逆，$\langle F,X'X^{-1}X'F\rangle=\|N g\|_{\pi_s}^2$。再用 $2Q_H-m-N=Q_H-Q_H^*$，
$$
 \begin{aligned}
 \langle F,(X''-X'X^{-1}X')F\rangle
   &=\langle (Q_H-Q_H^*)g,Ng\rangle-\langle g,N'g\rangle\\
   &=\sum_{i,j}\langle g,([N_j,Q_{H,i}]-\partial_iN_j)g\rangle .
 \end{aligned}
$$
$\partial_i$ 只在第 $i$ 个独立竖键过程上移动中间时刻，因此 $\partial_i H=-D_iH$、$\partial_i J=D_iJ$。令括号中算子为 $R_{ij}$。$R_{ij}1=0$，且 $\langle 1,R_{ij}g\rangle=0$，因为 $Q_{H,i}^*1=m_i$，而 $\partial_i\langle1,N_jg\rangle=0$ 在固定 $g$ 下给 $\langle1,(\partial_i N_j)g\rangle=-\langle m_i,N_jg\rangle$。各式都可先固定 $i,j$ 之外的全部坐标。

$R_{ij}$ 只含这两枚坐标上的 $H,J$ 表及其比值，二表各乘常数不影响算子。在每表将一个指定值归一为一以后，全部条目按 (3) 落在统一正紧区间。各矩阵项由上述有理式给出，故对条目有一致 Lipschitz 上盖。$i\ne j$ 时，把两份表均换成乘积表，只需在每一份中将一个角值改到行列式为零，费用 $O(K(i,j))$。此时 $N_j$ 与 $Q_{H,i}$ 对易且 $\partial_iN_j=0$。故原来 $R_{ij}$ 的范数至多 $C K(i,j)$，对角上用常数。由两侧消去常数，可先减去两坐标条件均值。两坐标条件方差由两份单站方差和乘固定常数上盖，因为条件表与公平表双向比较。用 (4) 和 $K$ 的行和界得 (5)。

## 两次矩阵最大值比较

取 $C_1>0$，令
$$
       r_-(s)=\frac{e^{C_1 s}-1}{e^{C_1 S}-1},\qquad
       r_+(s)=\frac{1-e^{-C_1 s}}{1-e^{-C_1 S}} .
$$
则
$$
           (T_\Lambda^2)^{r_+(s)}
                \preceq X(s)\preceq (T_\Lambda^2)^{r_-(s)}.         \tag{6}
$$
确实按 $r=r_-(s)$ 求导，$X_{rr}-X_rX^{-1}X_r$ 的符号等于 $X''-X'X^{-1}X'-C_1X'$ 的符号，后者按 (5) 非负。用[报告稿 (6) 的矩阵最大值原理](channel.md)并交换端点，得到右边。该原理的证明只需端点给出的上盖，其中一端为恒等阵即可。按 $r=r_+(s)$ 时曲率余项非正。对逆矩阵取曲率余项，等于原余项取负号后用 $X^{-1}$ 左右相乘。于是对 $X^{-1}$ 应用同一原理，再颠倒型序取逆，即得左边。

在 $s=0$ 有等号。取右导数，
$$
      r_-'(0)(-\log T_\Lambda^2)
               \preceq -X'(0)\preceq r_+'(0)(-\log T_\Lambda^2).
$$
按 (4) 得有限截面的 (1)。$C_1,S$ 均与横截面无关。

## 回到无限原格

令有限自由横截面穷尽整层。局部联合表收敛到题定原格。对任意固定柱函数 $F$，$\langle F,T_\Lambda^n F\rangle$ 由相距 $n$ 层的联合表给出，故这些矩全部收敛至 $T$ 的对应矩。于是对 $[0,1]$ 上的每个连续函数均有谱积分收敛。

先用 $(-\log x)\wedge M$，在零处取 $M$。有限截面上 (1) 的右段给
$$
      \langle F,(-\log T)\wedge M\,F\rangle
                           \le C\langle F,L F\rangle .
$$
这里右侧只对柱函数的有限支撑站求和。每站方差的上极限先用只给有限个其它站的方差上盖，再穷尽其它站即可。送 $M\to\infty$，柱函数谱无零原子，由稠密性 $T$ 单射。用[普通热浴速率稿 (2) 后的型核论证][core]，柱函数在 $L$ 的最大型域中是型核。闭性遂将此段传到完整热浴型域。

另一段可直接使用[稀疏报告稿 (4)–(7)](grid.md)的格上论证。取孔为单站，立体盒取半宽四个格距，观察第五层。所有实场赔率和贴壁估计在这些固定小宽度下仍成立，必要时加大固定分离常数。对无限格也可先固定有限组孔和有限维输入，$\Phi_\mathcal H$ 为 $T^{10}$ 在该输入空间的压缩。穷尽输入后由 $-x\log x$ 连续性，
$$
   \sum_{i\in I} E_\pi\operatorname{Var}(T^5F\mid \xi_{\ne i})
             \le C\langle F,-T^{10}\log(T^{10})F\rangle .
$$
$I$ 为任意固定间距充分大的有限站集。用有限种剩余类覆盖整层、再穷尽 $I$。在 $\operatorname{Dom}(-\log T)^{1/2}$ 中取 $G$，上式用 $F=T^{-5}1_{[a,1]}(T)G$，送 $a\downarrow0$ 由闭型下半连续得 (1) 的左段。此步避免要求对有限柱的对数高谱尾先取得一致可积。

(1) 给出真实层上的定量双向型比较。它不说明 $-\log T$ 是 Markov 生成元，也没有把两个生成元的比校成标量。Comparator C 仍待证。

[layer]: ../../../20261211-ising-c4-05/layer.md
[core]: ../../../20261211-ising-c4-05/evolution/heat-speed.md
[transfer]: ../../scale/plane.md
