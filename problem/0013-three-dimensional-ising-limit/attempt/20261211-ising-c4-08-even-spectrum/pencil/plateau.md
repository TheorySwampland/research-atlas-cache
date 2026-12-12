# 直接测量两个位置的动量份额

本端 Lacia。使用[有界剖面的模平移 (2)–(3)](../ward/algebra.md)、[交换正算子值测度 (1)–(2)](../ward/measure.md)、[局域向量的抛物线域 (3)](../ward/domain.md)、[推进高斯的对楔代表](../cluster/rate.md#两簇的测试)和[平面投影 (5)](../screen.md#有正欧氏时间间隔的测试)及各自候选上游。固定任一实际切线。这里要使用有界剖面在这枚切线上的模作用、正性、常数归一和谱序。相应的内部二阶矩在单簇只需不超过真实抛物线长度平方。本文和[外部全变差稿](variation.md)所测的算子不同。

## 结论

取实光滑函数 $0\le\phi\le1$，在零点的一段邻域恒零，在一点的一段邻域恒一，各阶导数有界。写
$$
     P_2=H_{\phi(\cdot/R)},\qquad
          P_1=H_{1-\phi(\cdot/R)}=b-P_2 .
$$
它们为强对易非负算子。在有界位置测度表示上，
$$
            P_2/b=\int\phi((Y+x)/R)\,\mu(dx)
                         \qquad(b>0).
$$
取两簇 $x_R=X_1\tau_R(X_2)\Omega$，$c_R=Z_1\tau_R(Z_2)\Omega$。四枚算子均在右楔取有界紧局域群光滑元，或再作推进 Gaussian，允许各固定阶平移微分。要求两槽的第 $j$ 簇奇偶性相同。置
$$
      dm_R=\langle c_R,E_{P_1,P_2}(d s_1,d s_2)x_R\rangle,\qquad
            m=n_1\otimes n_2,\qquad
             dn_j=\langle c_j,E_b(ds_j)x_j\rangle .
$$
取实偶 Schwartz 函数 $\eta$，积分一，Fourier 变换 $\chi$ 支于 $[-1,1]$、在零附近恒一。写 $\eta_T(s)=T\eta(Ts)$。对每个紧集 $D\Subset(0,\infty)^2$，
$$
 \boxed{\quad
       T\to\infty,\qquad T(\log R)^2/R^2\to0
       \quad\Longrightarrow\quad
       \|(\eta_T\otimes\eta_T)*(m_R-m)\|_{L^1(D)}\to0 .
      \quad}                                                       \tag{1}
$$
同样可用任何实偶 Schwartz 核，其 Fourier 变换光滑紧支且在零处为一，见下文。核可取非负。因 $m$ 在正象限内有密度，也可直接以该密度替代卷积后的 $m$。结论对两簇的有限和逐项成立，要求每个交叉项各簇同奇偶。这里没有声称 $m_R$ 本身有密度。对所有 $T=o(R^2)$ 以及允许各枚算子在不同楔时，见[频率加强 (1)](sharp.md)。

例如 $T=R^2/(\log R)^\gamma$ 可取任何 $\gamma>2$。重要的是动量变量的误差为 $1/T$ 的量级，明显小于外部位置比 $Y/R$ 读数中单簇横向位移所产生的 $1/R$ 量级。

## 一端范数可能增长的聚类

先记一条估计。$A_1,A_2$ 为翻号偶的有界局域算子，各在半径 $r_R$ 的标准双锥内，时心同为零，空间中心横向相距 $R$。设
$$
       r_R\log R/R\to0,\quad
       \|A_1\|+\|A_2\Omega\|\le C,\qquad
                  \|A_2^*\Omega\|\le C R^M .
$$
则一致有
$$
        \langle\Omega,A_1 A_2\Omega\rangle
             -\langle\Omega,A_1\Omega\rangle\langle\Omega,A_2\Omega\rangle
                         =o(1).                                    \tag{2}
$$
事实上可将两端各自居中。取通常时间能量 $E\ge0$，写
$$
       u(t)=\langle A_1^*\Omega,e^{itE}A_2\Omega\rangle,\qquad
       v(t)=\langle A_2^*\Omega,e^{-itE}A_1\Omega\rangle .
$$
两者在 $|t|<R/2$ 相等。它们是正、负谱上的有限复测度的 Fourier 变换，此处取正相位。记
$$
     \delta=L(\log R)/R,\quad \sigma=\sqrt{L\log R}/R,\quad
       h(s)=\int_{-\infty}^{(s-\delta)/\sigma}
                         e^{-u^2/2}\frac{du}{\sqrt{2\pi}} .
$$
$L$ 固定足够大。$h$ 在负谱及 $1-h$ 在 $s\ge2\delta$ 均为 $O(R^{-L/2})$。两份谱测度之差对 $h$ 的积分等于
$$
        \frac{1}{2\pi i}\int_{\mathbb R}
             e^{-it\delta-\sigma^2 t^2/2}\,\frac{u(t)-v(t)}{t}\,dt .
$$
确实 $h(s)-1/2$ 由同一核乘 $e^{its}$ 的主值积分得到，可对 $s$ 求导核对。常数项因 $u(0)=v(0)$ 消去。截去零邻域后的单频主值积分一致有界，由 $\sin t/t$ 的原函数有界和 Gaussian 的单调性即可，故能与有限测度换序。右侧积分只在 $|t|\ge R/2$，为 $O(R^M R^{-L/8})$。最后 $u$ 的低谱项模至多
$$
        \|\mathbf1_{\{E\le 2\delta\}} A_1^*\Omega\|\,\|A_2\Omega\|
                       \le C(r_R\delta)^p ,
$$
由[偶向量的低谱界](../screen.md#有正欧氏时间间隔的测试)在第一簇使用即可。故得 (2)，无需第二簇的伴随范数一致。

## 两份小谱和正时间移槽

先对四枚均作了推进 Gaussian 的测试证明 (1)。后面按范数去掉这道要求。第二槽可以取逐簇推进参数上的卷积，允许 Gaussian 乘固定指数或多项式。第一槽有对楔代表
$$
     c_R=C_R'\Omega,\qquad
        C_R'=\tau_R(Z_2')Z_1',\qquad
                    \sup_R\|C_R'\|<\infty .
$$
确实 $Z_j'\Omega=Z_j\Omega$ 且 $Z_j'$ 在反楔，可将 $\tau_R(Z_2')$ 移过 $Z_1$。此处代表的乘积次序需反转。置
$$
                       U(r,t)=e^{i r P_1+i t P_2}.
$$
将 $X_1$ 的推进参数 $h$ 截在 $|h|\le \log\log R$，记 $A_R$ 为此截断算子。算子范数误差为任意次 $O_N((\log R)^{-N})$。对 $r\ge0,\ |t|\le T$ 有
$$
                         \operatorname{Ad}U(r,t)(A_R)\in\mathcal M(W).
                                                                    \tag{3}
$$
$P_1,P_2$ 的正时间均给向内包含。负 $t$ 时只需 $A_R\in\mathcal M(W_{|t|\phi(\cdot/R)})$。原来的紧支撑在某个 $W_{c y^2}$ 内，推进后在 $W_{c e^h y^2}$ 内。因 $\phi(y/R)\le C y^2/R^2$，有 $T\phi(y/R)\le c e^h y^2$ 在所截参数上成立，故由几何包含得 (3)。

写 $u=A_R^*\Omega,\ z=V_R x_2$。用 (3) 与对楔的交换，得到
$$
      \boxed{\quad
      \langle c_R,U(r,t)A_R V_R x_2\rangle
                          =\langle C_R' U(r,t)u,U(r,t)z\rangle .
        \quad}                                                      \tag{4}
$$
注意第一槽反线性。对每个固定整数 $j\ge1$，
$$
                 \|P_2^j u\|+\|P_1^j z\|\le C_j R^{-2j}.          \tag{5}
$$
第一项用谱序 $P_2\le_{\rm sp} C Q/R^2$，第二项先横移回去，再用 $1-\phi(1+y/R)\le C y^2/R^2$。各单簇的 $Q^j$ 域由[抛物线域 (3)](../ward/domain.md#紧局域向量的-q-域)和推进的指数放大给出，截断后的积分界仍一致。这里从谱序到幂范数只需各门槛的高谱概率比较。

## 正时间的标量核

要检验 (1)，取支于 $D$ 的任意 Borel 函数 $q$，$|q|\le1$。对 $q_T=(\eta_T\otimes\eta_T)*q$ 取正相位 Fourier 表示，按第一个时间参数 $r\ge0$ 和 $r<0$ 分为两份 $q_T^\pm$。正份可以写成
$$
  q_T^+(s_1,s_2)
   =\int_{\delta_0}^{M_0} K_T(v-s_1) f_v(s_2)\,dv,\qquad
   \begin{cases}
       K_T(x)=(2\pi)^{-1}\int_0^\infty \chi(r/T)e^{-ir x}\,dr,\\
       f_v(s)=(\eta_T*q(v,\cdot))(s).
   \end{cases}                                                       \tag{6}
$$
固定 $0<\delta_0<M_0$ 覆盖 $D$ 的第一坐标。$\|f_v\|_\infty\le C$，$\|f_v'\|_\infty\le CT$，其 Fourier 系数的一次范数至多 $C_D T$。由 $|K_T(x)|\le C\min(T,1/|x|)$，$\|q_T^\pm\|_\infty\le C_D\log(2+T)$。故在正份的矩阵元中将 $X_1$ 换成 $A_R$，总误差为 $o(1)$。

式 (4) 中左侧谱变量记为 $\alpha=(\alpha_1,\alpha_2)$，右侧为 $\beta=(\beta_1,\beta_2)$，均表示 $P_1,P_2$。于是正份对固定 $v$ 所用核为
$$
                 K_T(v+\alpha_1-\beta_1)\,f_v(\beta_2-\alpha_2).
                                                                    \tag{7}
$$
这是作用于 $\langle C_R' E(d\alpha)u,E(d\beta)z\rangle$ 的双谱配对。下文均使用可分离函数的绝对可和积分，避免将这一双谱符号当成有有限全变差的测度。具体地，核为 $F(\alpha)G(\beta)$ 时配对取
$\langle C_R'\overline F(P)u,G(P)z\rangle$，模受两向量范数乘 $\|C_R'\|$ 控制。原始 (7) 的 Fourier 表示就满足这一要求。以下恒等式亦可先在两边有限谱分割上作，再以给出的积分上盖去分割。

## 只留下单簇光向动量

一致于 $v,q$，(7) 可换成
$$
                    K_T(v+\alpha_1+\alpha_2)\,
                            f_v(\beta_1+\beta_2)                    \tag{8}
$$
而配对误差为 $o(1)$。证明分四步。

1. 先将右侧限于 $\beta_1\le\delta_0/2$。去掉部分的向量范数为 $O(R^{-6})$，由 (5) 取三次。原始 Fourier 系数的一次范数至多 $C_D T^2$，故总误差趋零。此后 $d=v+\alpha_1-\beta_1\ge\delta_0/2$。
2. $K_T(d)$ 在双谱配对中可换成 $(2\pi i d)^{-1}$。事实上 $1/d=\int_0^\infty e^{-hv}e^{-h\alpha_1}e^{h\beta_1}dh$，两侧因子范数之积加上系数至多为 $e^{-h\delta_0/2}$。对 $K_T$ 分部 $N$ 次，因 $\chi$ 在零点恒一，其余项是 $O_N(T^{1-N})$ 倍 $d^{-N}$ 乘 Fourier 一次范数有界的核。$d^{-N}$ 同样可作 Laplace 积分。与 $f_v(\beta_2-\alpha_2)$ 的 Fourier 表示合并至多多付 $C_D T$，取 $N\ge4$ 即够。再将分母换为 $v+\alpha_1+\alpha_2$。差的分子为 $\alpha_2+\beta_1$，两分母的倒数各用 Laplace 分解，由 (5) 取一次给总误差 $O_D(T/R^2)$。
3. 现在第一因子只在左侧作用且有一致上盖。对第二因子先用
    $$
       f_v(\beta_2-\alpha_2)-f_v(\beta_2)
           =-\int_0^\infty \mathbf1_{\{\alpha_2>h\}}\,
                                         f_v'(\beta_2-h)\,dh .
    $$
    左边谱尾的范数积分至多 $C/R^2$，因为 $h\le R^{-2}$ 用普通范数，其余用 $\|P_2^2u\|/h^2$。右边导数一致为 $O(T)$。因此误差 $O_D(T/R^2)$。将 $f_v(\beta_2)$ 换为 $f_v(\beta_2+\beta_1)$ 再用一次 (5) 和导数上盖即可。这里没有为导数再付一次 Fourier 一次范数。
4. 此时可撤去右端的谱截断，并将 $(2\pi i(v+\alpha_1+\alpha_2))^{-1}$ 换回 $K_T(v+\alpha_1+\alpha_2)$，因为现在两个因子完全分离。还可将 $A_R$ 改回原来的 $X_1$，误差趋零。

至此 $\alpha_1+\alpha_2$ 和 $\beta_1+\beta_2$ 都是单簇的 $b$。取任一固定 $S\ge1$，还可在 (8) 将 $K_T$ 换为 $K_S$，代价在 $T\ge S$ 时至多 $C_N S^{-N}$，由参数 $v+\alpha_1+\alpha_2\ge\delta_0$ 上的普通分部即可。代回 (4) 的移槽，此时只用 $r\ge0$ 的普通 $b$ 平移保楔。故正份总配对等于
$$
 \int_{\delta_0}^{M_0}\frac{dv}{2\pi}\int_0^\infty
     \chi(r/S)e^{-irv}
       \left\langle c_R,(\operatorname{Ad}e^{irb}X_1)
                           V_R f_v(b)x_2\right\rangle dr
                       +o_R(1)+O_N(S^{-N}).                         \tag{9}
$$
所写残差是一致的，$S$ 在取大 $R$ 极限前固定。

## 只对第二簇使用长时间窗

在 (9) 的括号中，一致于 $v,q$ 和 $0\le r\le S$，有
$$
 \left\langle c_R,(\operatorname{Ad}e^{irb}X_1)V_R f_v(b)x_2\right\rangle
          -\langle c_1,e^{irb}x_1\rangle\,
                    \langle c_2,f_v(b)x_2\rangle
                                   \longrightarrow0 .              \tag{10}
$$
确实 $f_v(b)$ 的算子范数一致有界，所以先将各推进 Gaussian 截到任意大但固定的参数紧段，误差用算子范数尾，和 $R,T$ 无关。对紧定位算子定义
$$
          X_{2,v}=\int \widehat f_v(t)
                           (\operatorname{Ad} e^{itb}X_2)\,dt ,
            \qquad f_v(s)=\int \widehat f_v(t)e^{its}\,dt .
$$
有 $X_{2,v}\Omega=f_v(b)x_2$，$\|X_{2,v}\|\le C_D T\|X_2\|$。其支撑只沿 $v$ 坐标扩至 $O(T)$，因 Fourier 支撑在 $[-T,T]$。同一推进将 $v$ 坐标乘 $T^{-1/2}$，$u$ 坐标乘 $T^{1/2}$，两簇位于各自半径 $C_S\sqrt T$ 的双锥中，横距仍为 $R$。这里积分变量 $v$ 与纵向坐标仅在字母上重合。两簇严格类空。将同一簇的两槽因子排在一起，第二簇算子在横移前为 $A_2=Z_2^* X_{2,v}$。$\|A_2\Omega\|$ 有一致上盖，$\|A_2^*\Omega\|$ 至多付 $C_D T$。第一簇 $A_1=Z_1^*(\operatorname{Ad} e^{irb}X_1)$ 的算子范数一致有界且翻号偶。由 (1) 的尺度关系，$\sqrt T\,\log R/R\to0$。所以 (2) 适用，得到 (10)，再撤去固定的推进截断。

在 (9) 代入 (10)，随后将 $K_S$ 换回 $K_T$。为验证最后这一换回，仅需对单簇 $r\ge0$ 使用
$$
        \langle c_1,e^{irb}x_1\rangle
              =\langle Z_1'e^{irb}X_1^*\Omega,\Omega\rangle .
$$
所以第一变量积分仍是 $K_S(v+b)$，同样有严格离零的分部界。先令 $R\to\infty$ 再令 $S\to\infty$，即得
$$
          \sup_{|q|\le1,\ \operatorname{supp}q\subset D}
                     \left|\int q_T^+\,d(m_R-m)\right|\to0 .
$$
对 $q_T^-$，交换两槽后取复共轭，输入换成 $\overline q$，由 $\chi$ 实偶就回到正份。故两份相加后得到 (1)。

最后去掉四枚算子均有推进 Gaussian 的要求。对原紧局域群光滑算子，用窄推进 Gaussian 逼近，在算子范数中收敛，横移不改变此误差。因为整份 $q_T$ 只有 $\|\eta\|_1^2$ 的固定上盖，去该逼近时不再拆正负时间。更一般，所有能以这些两簇波在普通范数上按大 $R$ 上极限逼近、并在单簇上作相同逼近的测试都适用。对 Fourier 核不在零附近恒一的情形，取另一枚在其频率支撑恒一的紧支光滑 Fourier 窗，先用 (1) 于这个大窗，再卷积所需的 Schwartz 核。稍大紧片外的尾用 $\|m_R\|_{\rm TV}$ 一致有界及核的迅降。这样也可取非负核，例如紧支光滑实偶 Fourier 窗的逆变换的平方再归一。

**范围。** (1) 是实际平台动量份额在小尺度磨光后的普通矩阵元极限。它没有把 $P_1,P_2$ 当成与 $H$ 对易的外变量，亦没有直接给出以这两份谱投影同时截断压力两槽后的全变差。后者需另证内部图的定位。
