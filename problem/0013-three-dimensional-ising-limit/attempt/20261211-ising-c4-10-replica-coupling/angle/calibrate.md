# 随尺度分别选择两层的观测精度

取[任意倍率稿](uniform.md)的原格、体积 $v=S^{-3}$、$F$ 和两层物理密度 $\Xi$。本页改动观测时钟。各层时间 $t$ 的信号强度由**该层**在尺度 $(1+t)^{-1/3}$ 的真实局部振幅决定。后验仍是铁磁图，补全后各层给独立噪声。下文为条件性原格推导，沿用[弱竖键局部比较](relative.md)、[单层外部场与三阶上盖](envelope.md)和[原格历史](../clock/window.md)的候选前提。

## 时钟与下界

令
$$
 h_t=(1+t)^{-1/3},\quad B_e(t)=L_{e,h_t},\quad
 c_e(t)=B_e(t)^{-1},\qquad 0\le t\le R^3-1 .
$$
其中 $L_{e,d}$ 按[原单位稿](unit.md)。对每个细胞给一条记录，
$$
 \begin{aligned}
   a_t^e(i)&=E[F\Xi_{i,e}\mid\mathcal Z_t],\quad
   u_t(i)=c(t)a_t(i)/\|c(t)a_t(i)\|_2,\quad
   v_t(i)=(u_t^Y(i),-u_t^X(i)),\\
   dZ_j&=\sqrt{\epsilon v}\,v_t(j)\cdot(c(t)\Xi_j)dt+dW_j .
 \end{aligned}                                                       \tag{1}
$$
$c$ 作为对角矩阵作用。$\epsilon>0$ 为固定小常数。用[正交补全稿](../clock/completion.md)同一有限表推导，两个系数现在随确定时间变化。因为 $v_t\cdot(ca_t)=0$，仍有 $E_t F=0$，$a_t^e$ 为正鞅。写
$$
 \begin{aligned}
        G(T)&=A^{-1}E\sum_i v\min_e a_T^e(i),\\
        H(T)&=A^{-1}E\sum_i v\min_e [c_e(T)a_T^e(i)],\\
     \Gamma_T(s)&=A^{-1}E\sum_i v
                   \min_e [B_e(T)c_e(s)^2 a_s^e(i)] .
 \end{aligned}
$$
$A=E F^2$。特别 $\Gamma_T(T)=H(T)$。允许 $R,k$ 同时无界。存在统一的 $c,\delta>0$，对 $T_0\le T\le R^3-1$ 有
$$
 \boxed{\begin{aligned}
    T H(T)&\ge c\int_0^T\Gamma_T(s)\,ds
      \ \ge c\int_0^T\min_e\frac{B_e(T)}{B_e(s)}\,H(s)\,ds,\\
    H(T)&\ge c T^{-1+a/3+\delta},\\
    G(T)&\ge c\min_e B_e(T)\ T^{-1+a/3+\delta}
                 \ \ge c T^{-1+2a/3+\delta}.
 \end{aligned}}                                                     \tag{2}
$$
$a>1/2$ 是滑动幂的下指数。$G$ 采用原来的两层物理单位。这里没有[任意倍率稿 (1)](uniform.md)中的 $\rho(T)^2$ 因子，但改用了 (1) 的时钟。结论也不声称在所有尺度都胜过用当前真实振幅给出的单次下界。

## 在末端小盒单位内计算

以下固定 $T$。记 $h=h_T$，$B_e=B_e(T)$，$\xi_e=\Xi_e/B_e$，
$$
 r_t^e=a_t^e/B_e,\quad d_e(t)=B_e c_e(t),\quad
   \beta_t=\max_e d_e(t),\quad \sigma_t=\min_e d_e(t).
$$
$F$ 始终不变。此时[邻域稿](neighbor.md)的 $r_t,g_t,H(t),V_t(j)$ 正好对应 (1)。由滑动幂，对 $s\le t$，
$$
 c \left(\frac{1+t}{1+s}\right)^{a/3}
       \le\frac{d_e(s)}{d_e(t)}
       \le C \left(\frac{1+t}{1+s}\right)^{b/3},
 \quad
 \sigma_t H(t)\le \Gamma_T(t)\le \beta_t H(t).                    \tag{3}
$$
用正鞅和取小的凹性，$\Gamma_T(t)\le C\Gamma_T(s)$。$\int_0^t\beta_s^2ds\le C t\beta_t^2$，$t\beta_t^3\le C T$，$1/2<a\le b<3/4$。

在 $\xi$ 单位下，第一段及后面补全过程的每个竖键密度都在零和 $\epsilon\int_0^T d_X(t)d_Y(t)dt\le C\epsilon T$ 之间。任一局部距离 $d\le C_M h$，两份振幅在各自新单位下均至多 $C_M (1\vee(h/d)^b)$，在 $h$ 都为一。因此[弱竖键局部比较](relative.md#小盒中的弱竖键)与[任意倍率取整](uniform.md#统一近处核)的全部局部核及边界振幅估计在新单位下有统一常数。为核对，盒内零场核在打开竖键时的平方行和仍由 $4b<3$ 控制，深度求和由 $b<1$ 控制，局部易感率与竖键密度的乘积至多 $C_M\epsilon T h^3\le C_M\epsilon$。在纯细盒上，条件于全部粗站的额外磁化振幅仍由竖键密度乘粗站新振幅再乘细盒的单层易感率支付；当 $d\lesssim1/R$ 时粗站新振幅至多 $C (h/d)^b$。因而[任意源 (3)](source.md)可用 $l_{ij}=1\vee(h/d_{ij})^b$，这给[邻域稿 (1)](neighbor.md)及补全段所需的同类界。下文 $b_j,W_j,B_i,z$ 均用该邻域稿的定义。

## 互补模式

重复[重排 (1)–(6)](order.md)，作如下明确改动。
$$
 \begin{gathered}
   U_t^0(j)=d(t)u_t(j),\qquad
   L(j,t)=U_t^0(j)\cdot r_T(j),\qquad
   w_t(j)=\min_e (U_t^0(j))_e,\\
   I_{j,n}(t)=\mathbf1_{\{2^n\le L(j,t)/\beta_t<2^{n+1}\}},\\
   dK_{j,n}=I_{j,n}\sqrt{\epsilon v}\,U_t^0(j)\cdot\xi_j\,dt+dW'_{j,n}.
 \end{gathered}
$$
仍先给全 $Z$，再由低档到高档。以 $C$ 表 $\xi$ 单位的真实后验协方差核，作用按体积。$f_{\rm start}^e=B_e$，$D=C f$，在补全段第 $n$ 档用
$$
                 \partial_t f(j)=\epsilon I_{j,n} U_t^0(j)
                                             [U_t^0(j)\cdot D(j)] .
$$
$D$ 是正鞅，初值为 $r_T$，因为协方差漂移带有完全相同的 $\epsilon$。在 $j,s$ 的唯一活跃时刻 $\tau(j,s)$，令 $U(j,s)=U_s^0(j)\cdot D_{\tau(j,s)}(j)$。在位置与两段记录上用
$$
                     dQ_s(i,\omega)
            =\frac{v w_s(i) U(i,s)}{A\Gamma_T(s)}\,dP(\omega).
$$
确实 $E[U(i,s)\mid\mathcal Z_T]=L(i,s)$，且
$$
 E[w_s(i)L(i,s)\mid\mathcal Z_s]
             =w_s(i)U_s^0(i)\cdot r_s(i)=\min_e d_e(s)^2r_s^e(i).
$$
末端两层独立。以 $K^e$ 记各自 $\xi$ 单位下的普通后验协方差。$f_{\rm end}^e(i)$ 均下盖于 $\epsilon\int_0^T w_s(i)U(i,s)ds$，故
$$
           H(T)\ \ge\ \epsilon\int_0^T\Gamma_T(s)E_{Q_s}
                          \sum_z v \min_e K^e_{iz}\,ds .            \tag{4}
$$
此处的 $z$ 先跑遍全区，后面只用固定环带内的 $z$。

## 同时对标记时刻平均

令 $Y(t)=\int_0^t \Gamma_T(s)ds$。只用 $s\in\mathcal S=\{s:Y(s)\le2T\Gamma_T(s)\}$，它们承载至少 $Y(T)/2$。用 $\overline Q$ 表这些 $s$ 上按 $\Gamma_T(s)ds$ 归一化，再按 $Q_s$ 抽取位置和路径，并按 $\pi_i$ 抽取目标的概率。给定 $s,i,z$，在第一段、第二段各自过滤中，将未定权创新写成
$$
 \begin{aligned}
      dB_j&=d\widetilde B_j+\sqrt{\epsilon v}\,\alpha_j dt,\\
      dB'_{j,n}&=d\widetilde B'_{j,n}+\sqrt{\epsilon v}\,\alpha'_{j,n}dt .
 \end{aligned}
$$
第二段还给定全第一段。所需上盖为
$$
 \boxed{\quad
  \epsilon E_{\overline Q}\int_0^T\sum_{j\in B_i}v b_j\beta_t
          \big(|\alpha_j|+\sum_n I_{j,n}|\alpha'_{j,n}|\big)dt
                               \le C_M\sqrt\epsilon .
 \quad}                                                            \tag{5}
$$

**第一段早期。** 在区间 $[r,2r]$，$r=s2^{-n}$，$n\ge1$，目标密度分子为
$$
  \eta_{2r}(i)=E[\min_e d_e(s)^2r_s^e(i)\mid\mathcal Z_{2r}]
                 \le C\beta_s\,g_{2r}(i).
$$
由 (3)、$r\Gamma_T(r)\le C Y(s)$ 及 $s\in\mathcal S$，
$$
      \frac{\beta_s H(r)}{\Gamma_T(s)}
                      \le C\frac T r \frac{\beta_s}{\sigma_r}
                      \le C (T/r)^{1+b/3}.
$$
故[邻域参考 (4)](neighbor.md)的对数至多 $C_M\log(2T/r)$。在所有这些区间求和得 $C_M\sqrt\epsilon$，因为 $h^3 r\beta_r^2\le C(r/T)^{1-2b/3}$。这是逐个 $s\in\mathcal S$ 的上盖。

**第一段后期。** $t\ge s$ 时标签密度分子为 $w_s(i)U_s^0(i)\cdot r_t(i)$。按[分段漂移稿](record.md)消分母后，三阶界的第一项由行和支付，第二项用 $|v_t|\cdot(d r_t)\le2g_t$、$w_s\|U_s^0\|_1\le C\beta_s^2$ 和[邻域稿 (2)](neighbor.md)的列和。得
$$
     E_{Q_s,\pi_i}\sum_{j\in B_i}v b_j|\alpha_j|
          \le C_M h^3\left[\beta_t+
                             \frac{\beta_s^2 H(t)}{\Gamma_T(s)}\right].
$$
在 (5) 中先对 $s$ 平均，第二项所需的时间积分由
$$
 \int_0^T\beta_t H(t)\int_0^t\beta_s^2ds\,dt
        \le C\int_0^T t\beta_t^3 H(t)dt\le C T Y(T)
$$
支付。第一项用 $\int_0^T\beta_t^2dt\le CT$。这一段合计 $O_M(\epsilon)$。

**互补段。** 给定 $s,i,Z$，至 $\tau(i,s)$ 的密度为 $U_s^0(i)\cdot D/L(i,s)$，此后不再变化。消去密度分母，用[任意源 (3)](source.md)，活跃且在标记之前时
$$
 E_{Q_s}[|\alpha'_{j,n}(t)|\mid i,\mathcal Z_T]
       \le C_M l_{ij}\left[\beta_t+
                       \frac{\beta_s L(j,t)}{L(i,s)}\right]
       \le C_M' l_{ij}\beta_t .
$$
末步正是按 $L/\beta$ 分档的用途。每个位置每个原时刻只活跃一次，故这段也只付 $O_M(\epsilon)$。证得 (5)。

## 末值核

真实末值实场质量为
$$
 y_j=\sqrt{\epsilon v}\int_0^T d(t)v_t(j)dZ_j
   +\sqrt{\epsilon v}\sum_n\int_0^T I_{j,n}d(t)u_t(j)dK_{j,n}.
$$
将 $Z,K$ 分别换成 $\widetilde B,\widetilde B'$ 得 $N$。按[正幂稿的布朗参考](power.md#真正的布朗参考)，给定 $s,i,z$，$N$ 是两层独立白噪声，第 $e$ 层每个细胞方差为 $\epsilon v\int_0^T d_e(t)^2dt\asymp\epsilon vT$。先把互补段的创新按给定第一段后确定的档号排回原序，再作可预测正交旋转，末步乘确定的各层 $d_e(t)$。无须各层最终方差相同。

这里有
$$
                E_{\overline Q}\sum_{j\in B_i} b_j |y_j-N_j|
                              \le C_M\sqrt\epsilon .               \tag{6}
$$
详述[自由盒比较](power.md#两段后验均值的局部控制)中的换单位。较大的局部自由盒与全图均值相差至多对应深度的振幅，中央为 $O_M(1)$，盒内局部协方差至多 $C_M l_{jr}^2$。在任一段，局部均值的布朗括号至多 $C_M\epsilon h^3\int_0^T\beta_t^2dt\le C_M\epsilon$，用了 $4b<3$。内外均值差引起的总变差也至多 $C_M\epsilon$，用同一深度求和。附加漂移项在中央 $j$ 先按 $v b_j$ 求和，再用 $\sum_j v b_j l_{jr}^2\le C_M h^3$，所付期望由较大盒的 (5) 上盖于 $C_M h^3\sqrt\epsilon$。故全图均值的时间上确界按 $v b_j$ 求和后的期望至多 $C_M h^3$。代回 $y-N$，普通漂移所需至多 $C_M\epsilon h^3\int_0^T\beta_t^2dt$，附加漂移由 (5) 直接支付，即得 (6)。

现在对相距 $4h$ 至 $6h$ 的 $i,z$，按[正幂稿最后一节](power.md#从一对位置到传递)比较后验协方差。当前两层零场核各有一致正下盖，移去远处报告误差可先用大 $M$ 压小，中央三阶导数由 $C_M b_j$ 支配。纯高斯基准的无量纲精度至多 $C\epsilon$。故由 (6) 选充分小 $\epsilon$，得到
$$
                   E_{\overline Q}\min_e K^e_{iz}\ge c>0 .
$$
几何和常数只须预先选一次。用环带体积至少 $c h^3$，在 (4) 中舍弃 $\mathcal S$ 以外的时刻就得 $H(T)\ge c\epsilon h^3Y(T)$。这给 (2) 第一行。

最后令 $V(T)=\int_0^T (1+s)^{-a/3}H(s)ds$。由 (3) 和 (2) 第一行，$T V'(T)\ge c V(T)$。固定小时间内 $H$ 有一致正下盖，可用[任意配平协议的下尾](../clock/tail.md)在两层确定总精度 $\epsilon\int c_e^2$ 上分别应用，或用固定小盒的局部协方差。故 $V(T_0)\ge c$。积分再代回得 (2) 后两行。

## 与历史的衔接

若 $m\mid R$，$T=(R/m)^3-1\ge T_0$，则同样有
$$
 \boxed{\quad
 G(T)\ \le\ \frac C T\int_0^T A^{-1}E\sum_i v
           \min_e\!\left[\frac{B_e(T)^2}{B_e(s)^2}a_s^e(i)\right]ds
       \ \le\ C_\eta e^{-c_\eta H_\eta(m,R;k)} .
 \quad}                                                            \tag{7}
$$
$H_\eta(m,R;k)$ 是[中间尺度稿](../clock/window.md)的分离历史，非本页的 $H(T)$。首式在后半段用 (3) 及 $G$ 非增。为核对次式，采用[正交补全 (2)–(5)](../clock/completion.md)的有序端点耦合，互补报告此处只用原序。令 $dR^e=v_t^e dZ+u_t^e dK$，每枚细胞输出
$$
            \widehat\Xi_e=
           \frac{\int_0^T c_e(s)dR^e(s)}
                    {\sqrt{\epsilon v}\int_0^T c_e(s)^2ds}.
$$
给定原信号后，输出为该层物理密度加独立噪声，每胞噪声方差 $(\epsilon v\int c_e^2)^{-1}$。每端输出的两层位移非负。按补全稿的鞅倒推，在给定时刻参与积分的两份位移率取小，其期望正是
$$
            \frac{1}{E F_+}\,
          E\min_e\left[\frac{c_e(s)^2 a_s^e(i)}
                              {\int_0^T c_e(t)^2dt}\right].
$$
由 $\int c_e^2\asymp T/B_e(T)^2$，此量按时空积分下盖于 (7) 中项乘固定正常数。宽度 $m/R$ 立方上的平均噪声标准差至多 $C_\epsilon B_e(T)$，两层各自在本层初始振幅单位内有界。故[中间尺度稿 (2)](../clock/window.md)的历史上盖证明可逐项应用，改变固定常数即可。得到 (7)。

即便取 $m=1$，(2) 只保证统一的 $G(R^3-1)\ge c R^{-3+2a+3\delta}$。现有 $\delta$ 仍不能排除 (7) 的历史损失。

## 固定倍率的加强

若 $B_+(s)/B_-(s)\le C_*$ 于所有所取时刻，$B_+,B_-$ 分别取两层振幅的大者和小者，则另有
$$
         G(T)\ge c_* B_-(T)^2 T^{-1+\delta_*}.                      \tag{8}
$$
事实上 (2) 第一行给
$$
 \frac{T H(T)}{B_-(T)}
        \ge c C_*^{-1}\int_0^T \frac{H(s)}{B_-(s)}\,ds .
$$
正幂积分后用 $G(T)\ge B_-(T) H(T)$。固定整数倍率时，滑动幂保证假设成立，(8) 中常数可依赖该倍率。任意倍率下另见[以真实较小振幅计的增益](native.md)。
