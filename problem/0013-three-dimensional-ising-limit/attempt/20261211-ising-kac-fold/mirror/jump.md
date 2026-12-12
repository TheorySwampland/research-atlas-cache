# 从原格普通热浴保留精确的分离跳跃耗散

采用[第一层标记 (1)–(5)](mark.md)、05 端[热浴边 (1)–(4)][edge]、[普通速度][speed]与[凸序 (1)–(5)][entropy]、07 端[校正 (6)][ordinary]及所列输入。本页在其条件下证明 07 端[瞬时公式 (1)][strict]中**位置跳跃一项**是实际耗散的下界，系数精确。无须假定[联合闭型入域][domain]。仍是候选，不要求切线唯一。

07 端的[等号刻画 (1)–(7)](../../20261211-ising-c4-07-radial-comparison/shell/strict.md)亦以格上的分离换站费用推出严格性。本页所需的额外结论是取回**全体距离的已标定核**，以便使用具体的联合型范数。

## 真面结论

固定一条实际归一切线及[标记稿](mark.md)的 $M=M^H,k>0$。用 05 端凸序稿的 $T_0,U,F,W_{\rm low}$，其中 $U,W_{\rm low}$ 为固定正高度正磁平均，$F$ 为固定正高度有界紧支读数。记
$$
  u_t=b_{U_{T_0-t}},\quad v_t=b_{F_{T_0-t}},\quad
  w_t=b_{(W_{\rm low})_t},\quad r_t=v_t/u_t,\qquad 0\le t\le T_0 .
$$
下标表示在己侧继续离面相应高度。$\mu(d\xi,dy)=\pi_X(d\xi)M_\xi(dy)$。给定光滑凸函数 $\Phi$，令
$$
    I(t)=\int w_t u_t\Phi(r_t)\,d\mu,\qquad
    B_\Phi(b,a)=\Phi(b)-\Phi(a)-(b-a)\Phi'(a).
$$
则每个时刻有
$$
 \boxed{\quad
    I'(t)\ \ge\
       2E\iint k(y,z)\, w_t(y)u_t(z)
           B_\Phi(r_t(z),r_t(y))\,M(dy)M(dz).
 \quad}                                                            \tag{1}
$$
可只取 $\Phi(x)=x^2/2$。令上下参考在所读时刻均为 $H$，$F$ 在这一时刻取所需的任意正高度读数，得
$$
       E\iint k(y,z)|b_F(y)-b_F(z)|^2 M(dy)M(dz)<\infty .           \tag{2}
$$
这里可先把时间区间取小，同时把上下三枚读数都预先向下平移所需的小量。关于尺度及磁单位的全部常数已由普通速度确定。(1) 对应于对所有**有序**点对积分。其余热浴耗散非负，本稿不把它认作零。

## 格上保留一类非负项

用 $K$ 表[边稿 (2)][edge]的非负自伴算子，$S_\tau=e^{-\tau K}$ 在
$\mathscr E=\bigoplus_i L^2(\pi,a_i)$ 上保正，边函数不读该站。置 $\lambda_R=\gamma_*R/2$。按[凸序稿][entropy]把上侧的 $u^R_t,v^R_t$ 和下侧的 $w^R_t$ 取为相应原格普通热浴预测的半差。每端可先作正高度预测，余段用热浴，保留小于最小高度的固定正时间余量。于是 $x_t^R=(u^R_t,v^R_t)$ 向早时用 $S$ 推进，$w_t^R$ 向晚时用 $S$ 推进。$u^R_t,w^R_t>0$ 几乎处处，因初始正磁平均有严格正梯度且 $S$ 下盖不换站的正热浴。微观时间与宏观时间相差 $\lambda_R$。

真面 $r_t$ 统一有界，$u_t,w_t$ 有固定正常数上下界，见[闭型稿][form]。可先在所需紧区间外稍远令 $\Phi''$ 光滑减到零，故 $\Phi$ 两端线性。记
$$
      P(u,v)=u\Phi(v/u),\qquad
      p(r)=(\Phi(r)-r\Phi'(r),\Phi'(r)),
      \qquad
      B(x',x)=P(x')-p(v/u)\cdot x'.
$$
$P$ 在 $u\ge0$ 有 Lipschitz 连续延拓，$p$ 有界，$B\ge0$，$B(x',x)=u'B_\Phi(v'/u',v/u)$。格上
$I_R(t)=\lambda_R\langle w_t^R,P(x_t^R)\rangle_{\mathscr E}$
趋于 $I(t)$，由[凸序稿 (5)][entropy]。以下先取连续有界柱 $F$。有限批正磁窗作为初值可按该稿的壳表示。

令 $0\le\chi(y,z)\le1$ 连续，紧支在互异点对中。记 $J$ 为边算子的换站正核，即 $K=I+G-J$，$G$ 在各站上分别为可逆环境热浴。令 $J_\chi$ 为逐对乘 $\chi(i/R,j/R)$ 的正核。以 $d\gamma(\alpha)$ 表边空间权，$\alpha$ 记站和该边上的其余记录。则对任意 $a<b$ 在所取时间段内，
$$
   I_R(b)-I_R(a)\ge
     \int_a^b\lambda_R^2\!\iint
       w_t^R(\alpha)B(x_t^R(\alpha'),x_t^R(\alpha))\,
                    d\gamma(\alpha) J_\chi(\alpha,d\alpha')\,dt.   \tag{3}
$$
说明这一形式对无限面同样有效。步长 $h>0$ 时，差除以 $\lambda_R$ 恰为
$$
 \int w_t^R(\alpha)\{S_{\lambda_R h}P(x^R_{t+h})(\alpha)
             -p(v_t^R/u_t^R)(\alpha)\cdot
                          S_{\lambda_R h}x^R_{t+h}(\alpha)\}
                                                       d\gamma(\alpha).
$$
因为 $J$ 有界，[边稿 (3)][edge]的正扰动级数允许只保留
$$
    e^{-\lambda_R h}\int_0^{\lambda_R h}
       e^{-sG} J_\chi e^{-(\lambda_R h-s)G}\,ds .
$$
其它保正算子乘上任一支撑线余量均非负，可先只取可数有理斜率参数，再取极限，无须表示一般正算子的逐行核。除以 $h$，由强连续性和 $P$ 的 Lipschitz 界得到 (3) 的被积式。固定 $R$，$I_R$ 局部绝对连续，因为边向量有正时间余量，故可积分。若还要保留记录方向的某一类耗散，可在同一分解中保留零次项，或先对有限组环境翻转与换站一起用正扰动。两份费用不重叠。

## 换站核的首项

令 $\xi$ 为面记录，$C_{ij}=\Gamma_\xi(s_i,s_j)$ 是上方第一层的条件协方差，$a_i,\kappa_i,G_i$ 及 $k_R$ 沿用[标记稿](mark.md)。写 $g_i=G_i(H)>0$。在 $\chi$ 支撑的互离站对上一致有
$$
  d_{ij}=(2+o(1))a_j\kappa_i\kappa_j C_{ij}
        =(2+o(1))a_j g_i g_j k_R(i,j).                             \tag{4}
$$
$d_{ij}$ 为[边稿 (1)][edge]中给定两站外底面后的 $j$ 站正概率在 $i$ 站换号时的增量。为查系数，令 $Z$ 为上半配分，按[翻转 (5)](flip.md)，
$$
 \frac{Z(\xi^{ij}) Z(\xi)}
      {Z(\xi^i)Z(\xi^j)}
      =1+4\xi_i\xi_j\kappa_i\kappa_j C_{ij}.
$$
两站无直接横键，下半贡献完全相同。故面上两站条件表的有效 Ising 耦合为
$\xi_i\xi_j\log(1+4\xi_i\xi_j\kappa_i\kappa_j C_{ij})/2$。
由固定有限能和 $C_{ij}=o(1)$，对条件正概率作一次展开即得 (4)。后一小量由严格壁臂，亦由 $C_{ij}=k_R g_i g_j/(\kappa_i\kappa_j)$ 及分离上盖。误差是相对误差。

给定其余记录，换站边的两个符号是[边稿][edge]中按 $m_{ij},m_{ji}$ 分别抽取的两个独立符号。它们的联合表相对于真实两站表逐项为 $1+o(1)$。确实条件表有统一正下盖，有效耦合趋零，零耦合时两种表恰相同。相应的边总权为 $w_i^{\rm edge}d_{ij}$，其中 $w_i^{\rm edge}=E[a_i\mid\xi_{\ne i,j}]=(1+o(1))a_i$。故 (3) 右侧在每个时刻的值为 $1+o(1)$ 乘以下**同一张面上**的非负量的期望，
$$
 \mathcal J_R=2\lambda_R^2\!
      \sum_{i,j}\chi(i/R,j/R)
       a_i a_j g_i g_j k_R(i,j)
                    w^R_i B(x^R_j,x^R_i).                          \tag{5}
$$
下标 $t$ 暂略，热浴边函数在该张面上忽略自己的符号。因为用相对密度比较，不需要先估计含全部跳的绝对总量。

## 校正的系数

由[普通速度 (6)][ordinary]，对 $W=\Pi1$ 取一列非负有界连续环境函数 $\theta$ 在 $\mathscr U$ 中趋于 $W$。可选不读原点。三端可同时把各自的热浴边梯度改为
$$
     \widehat z_i^J=\theta_i G_i(J)=\theta_i g_i\, b_{J,R}(i),
 \quad
   \lim_{\theta\to W}\limsup_R
         E_\pi\lambda_R\sum_i a_i|z_i^J-\widehat z_i^J|^2=0 .       \tag{6}
$$
对一般正高度预测，用[凸序稿 (2)、(5)][entropy]的逼近，把 $J$ 先预测到仍有严格余量的较近一层。固定时刻在整面强收敛下以有界紧片柱逼近这一层，然后利用热浴与物理端的正时间到梯度的统一算子界。对固定微观环境时间的边半群为压缩，最后用[短时环境 (2)][root]取连续环境逼近，得同一 (6)。

这里要避免把二次估计直接乘上无上界的随机质量。定义
$$
                N_R(z)=\lambda_R\sum_{i/R\in D} a_i g_i |z_i|
$$
其中 $D$ 包含两份位置支撑。由 Cauchy，$N_R(z)$ 至多是 $M_R^1(D)$ 和 $\lambda_R\sum a_i|z_i|^2$ 两者平方根的乘积。因此对热浴梯度它依概率有界，对 (6) 的误差它在上述两步极限中依概率趋零。$p(v/u)$ 作为上半单位圆的函数有 Lipschitz 延拓，因为 $\Phi$ 两尾线性。$\widehat w_i/\widehat u_i$ 在非零处有确定上界，由[标记 (2)](mark.md)及清洁 Harnack。故
$$
 \begin{aligned}
 |w_i B(x_j,x_i)-\widehat w_i B(\widehat x_j,\widehat x_i)|
    \le C\Big[(|w_i-\widehat w_i|+|x_i-\widehat x_i|)|x_j|
                              +|\widehat w_i|\,|x_j-\widehat x_j|\Big].
 \end{aligned}
$$
$\widehat x_i=0$ 时约定整项为零，因为此时 $\widehat w_i=0$。上式也涵盖微观 $v_i/u_i$ 很大的站。$k_R$ 在互离紧片一致有界，故 (5) 的改动在两步极限中依概率趋零。

换成帽号后，(5) 恰好是
$$
 2\iint\chi(y,z)\, k_R(i,j)\,
       b_{W_{\rm low},R}(i)b_{U,R}(j)
       B_\Phi\!\left(
          \frac{b_{F,R}(j)}{b_{U,R}(j)},\frac{b_{F,R}(i)}{b_{U,R}(i)}
                \right) M_R^\theta(dy)M_R^\theta(dz) .
$$
读数仍取所定时刻的高度。由[标记 (1)–(2)](mark.md)，固定 $\theta$ 时有联合弱极限，在真面用相应的 $k,w_t,u_t,r_t,M$，另乘
$$
                  \left(\langle1,\theta\rangle/\|W\|^2\right)^2 .
$$
让 $\theta\to W$，正交投影给 $\langle1,W\rangle=\|W\|^2$，系数正好为一。这里每端各只有一份短时校正。直接将其当成梯度平方会漏掉这次核对。

## 下极限和时刻

因此 $\mathcal J_R$ 在分布上趋于上述真面随机积分。由非负性，对期望取下极限，再对时间用 Fatou。以凸序稿的端点传递对 (3) 取极限，最后以连续掩膜递增穷尽互异点对，得到 (1) 的区间积分式。真面 $u_t,v_t,w_t$ 在 $L^2(\mu)$ 强可微且有相应有界性，故 $I'$ 连续。右侧关于 $t$ 下半连续，沿强收敛列取逐点子列后用 Fatou，分离处 $k MM$ 的边际对 $\mu$ 绝对连续。故 (1) 逐时刻成立，端点取单边。将 $F$ 换成一般有界正高度读数时，先留正高度余量，以同界的连续柱读数二次逼近。正时间预测给梯度二次逼近，端点用有界比值，右侧用同一下半连续性。这完成证明。

所得 (2) 只控制联合型中的位置部分。把其他耗散也传到真面、再证明在指定型核内可逼近，仍是另外的问题。这里没有推出 Comparator C。

[edge]: ../../20261211-ising-c4-05/evolution/heat-edge.md
[speed]: ../../20261211-ising-c4-05/evolution/heat-speed.md
[entropy]: ../../20261211-ising-c4-05/evolution/heat-entropy.md
[ordinary]: ../../20261211-ising-c4-07-radial-comparison/shell/ordinary.md
[root]: ../../20261211-ising-c4-05/evolution/heat-root.md
[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[strict]: ../../20261211-ising-c4-07-radial-comparison/shell/entropy.md
[domain]: ../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
