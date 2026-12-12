# 全空间上有界位置乘子的强连续性

Lacia，ising-02。采用[弱位置读数 (1)–(2)](weak.md)及全部候选输入，另用 t13v [楔 Tomita 算子 (1)–(3)](../../20261211-ising-kac-fold/modular/wedge.md)、08 [代数稿 (2)、(5)–(6)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)。下面改用一般弱零测试，不要求局域多项式的次数或支撑直径对切线序列一致。只取固定的有界位置剖面，未给无界二次剖面同样结论。

## 结论

设 $X_i\to X$ 为任意实际磁切线列，全部采用单位轴距二点归一。沿用[共同磁测试](weak.md#结论及收敛约定)定义的强弱收敛。$b$ 为光向动量，$h_g=H_g/b$，$Y=i\partial_k$，在 $b>0$ 有
$$
               h_g=\int g(Y+v)\mu_X(dv).
$$
对所有固定 $g\in C_b(\mathbb R)$ 和 $b>0$ 内任意强收敛向量列 $\xi_i\to\xi$，
$$
 \boxed{\quad
        h_{g,X_i}\xi_i\longrightarrow h_{g,X}\xi,\qquad
        \mu_{X_i}(g)\xi_i\longrightarrow\mu_X(g)\xi
                            \qquad\text{强}.
       \quad}                                                       \tag{1}
$$
尤其任意固定有限乘积继承强连续性。$h_g$ 对一般连续有界函数由上式积分定义。这一结论只用有界剖面的模平移和物理半阶域控制，无需先对所有位置乘子证明速度等号。

## 在左楔内测试弱零列

固定实 Schwartz 剖面 $g$，$A$ 为右楔内固定的形式 Hermitian 磁场多项式，所用测试支撑均为右楔内部的紧集。令
$$
                 \eta_i=H_{g,X_i} A_i\Omega_i,\qquad
                 \eta=H_{g,X} A\Omega.
$$
下标 $i$ 表相同磁测试在 $X_i$ 的取值。$H_g$ 的 $b$ 界使 $\eta_i$ 一致有界。取左楔 $W_-$ 的标准实空间 $K_{-,i}$。若 $\zeta_i\in K_{-,i}$ 弱趋于零，则对实光滑紧支 $\rho$，$\operatorname{supp}\rho\Subset W_-$，有
$$
       \boxed{\qquad
         \langle V_{\rho,i}\zeta_i,\eta_i\rangle\longrightarrow0,
          \qquad V_{\rho,i}=\int \rho(t)U_i(t)\,d^3t .
       \qquad}                                                      \tag{2}
$$
其中 $U_i(t)$ 为时空平移。

先说明左楔内的形式 Hermitian 磁多项式真空向量在 $K_{-,i}$ 中实稠密。由[弱读数稿 (2) 的截断](weak.md#逐条的磁多项式通量)，有界谱截断保持从属，故这些向量属于 $K_{-,i}$。其复张成在 Hilbert 空间稠密，且对沿楔的推进群不变。记 $B_i$ 为右楔约定下的推进生成元，$S_{-,i}=\mathcal J_i e^{\pi B_i}$ 是左楔 Tomita 算子。与 t13v 楔稿的证明相同，所述复张成在 $S_{-,i}$ 的图域中为核。确实 $e^{-\epsilon B_i^2}$ 从底空间到此图域有界，在复张成上可用推进群的有限和作图范数逼近，最后 $\epsilon\downarrow0$。取实部 $(1+S_{-,i})/2$ 即得所需实稠密性。

为证 (2)，对每个 $i$ 以这类 $C_i\Omega_i$ 逼近 $\zeta_i$ 到普通范数误差 $1/i$。于是 $\chi_i=V_{\rho,i}C_i\Omega_i$ 仍弱趋零，而且在 $D_i$ 的所有固定阶图中一致有界，$D_i$ 是时间能量。弱收敛用[共同向量族](weak.md#共同向量族)对平移群的强连续性，图界用共同卷积和 $C_i\Omega_i$ 的普通范数。把 $C_i$ 作同一实平移卷积，支撑仍在左楔，且与楔边界留有仅依赖 $\rho$ 的正余量。在 $u=0$ 的因果交之间可取同一阶跃 $\rho_0$，因为左楔测试有 $v<-c_\rho$，右楔固定测试有 $v>c_A$。这里 $v$ 是几何光向坐标，$c_\rho,c_A>0$，左楔测试的支撑直径不受限。

由[磁多项式通量 (2)](weak.md#逐条的磁多项式通量)及两楔间的局域交换，得到
$$
          \langle\chi_i,\eta_i\rangle
                 =\mathcal I\big(L_{g,i}\Omega_i,A_i\chi_i\big).
                                                                    \tag{3}
$$
确实可对每个固定 $i$ 在紧支平移参数上先用有限和，逐项用同一阶跃，再取其图极限。左、右磁场乘积在共同能量光滑域上可换序，因类空分离处的实场自伴闭包强对易且保持此共同域。$L_g\Omega$ 为阶跃应力波，$\mathcal I(u,w)=\langle u,w\rangle-\langle w,u\rangle$。等式只用到每个 $i$ 单独的通量结论，**不需要**把变化的 $C_i$ 本身作为一族固定测试来取切线极限。

由 $A$ 固定及 t13v 的磁场能量界，$A_i\chi_i$ 在每一固定能量图一致有界。按[弱读数稿](weak.md#逐条的磁多项式通量)的单条谱积分估计，$L_{g,i}\Omega_i$ 在负阶能量图中可一致逼近为固定时空 Schwartz 应力波 $T_i(F)\Omega_i$。对每个固定逼近，(3) 右侧的首个配对等于
$$
          \langle A_i^* T_i(F)\Omega_i,\chi_i\rangle .
$$
首槽强收敛，由混合 Wightman 分布连续性。第二槽弱趋零。共轭项同样趋零，去掉一致逼近就得到 (2)。

## 一般弱零列

对任意弱趋零的 $\zeta_i\in\mathcal H_i$，固定 $\epsilon>0$，置 $F_{\epsilon,i}=e^{-\epsilon B_i^2}$。则 $F_{\epsilon,i}\zeta_i$ 以及 $S_{-,i} F_{\epsilon,i}\zeta_i$ 都弱趋零。确实 $e^{\pi B_i-\epsilon B_i^2}$ 是推进谱的有界连续函数，对应的推进积分核一次可积。$\mathcal J_i$ 是楔反射反酉，保持强收敛，因为在磁多项式上只作固定的几何变换和复共轭，见 t13v 楔稿。于是
$$
  F_{\epsilon,i}\zeta_i
      =\tfrac12(1+S_{-,i})F_{\epsilon,i}\zeta_i
                   +i\,\tfrac1{2i}(1-S_{-,i})F_{\epsilon,i}\zeta_i
$$
的两枚实部件都在 $K_{-,i}$ 且弱趋零。故
$$
          \langle V_{\rho,i} F_{\epsilon,i}\zeta_i,\eta_i\rangle
                             \longrightarrow0                      \tag{4}
$$
对每个固定 $\epsilon,\rho$ 成立。

要去掉两次平滑，只需 $\eta_i$ 有平移和推进的统一连续模。08 代数稿 (5)–(6) 给
$$
         \|(1+D_i)^{1/2}\eta_i\|\le C_{A,g}.
$$
具体用 $E=1+a+b$，该稿对 $|\langle E\xi,H_g A_i\Omega_i\rangle|$ 的界只需 $\|\sqrt E\,\xi\|$ 及 $A_i\Omega_i$ 的固定阶能量界，后者对切线一致。平移谱在正锥，所以
$$
        \|(U_i(t)-1)\eta_i\|\le C_{A,g}|t|^{1/2}.
$$
另有 $\|(e^{isB_i}-1)\eta_i\|\le C_{A,g}|s|$ 对 $|s|\le1$。事实上沿楔推进将 $H_g$ 乘 $e^{\pm s}$，且 $A_i\Omega_i$ 在 $b$ 图中有一致的推进一阶上盖。对后一项只需对固定磁测试的几何变换求导，再用时间能量界。

取 $\rho$ 为支在 $W_-\cap\{|t|<\delta\}$ 的光滑非负概率核。把 (4) 的两个因子按反序移至 $\eta_i$ 一端，误差至多
$$
        \|\zeta_i\|\big(\|(V_{\rho,i}^*-1)\eta_i\|
                                 +\|(F_{\epsilon,i}-1)\eta_i\|\big).
$$
由上述连续模和 Gaussian 积分，这对所有 $i$ 一致趋零，先令 $\delta\downarrow0$，再令 $\epsilon\downarrow0$ 即可。故
$$
          \boxed{\qquad
              \langle\zeta_i,\eta_i\rangle\longrightarrow0
                      \quad\text{对任意弱零列}.
                 \qquad}                                           \tag{5}
$$

## 强收敛及去掉外坐标

由[磁多项式通量](weak.md#逐条的磁多项式通量)，$\eta_i$ 对左楔固定磁多项式测试的配对收敛到 $\eta$ 的对应值。该族复张成稠密且 $\eta_i$ 一致有界，故 $\eta_i$ 弱收敛到 $\eta$。取任一强趋于 $\eta$ 的向量列 $\eta_i^0$，可按公共测试表对角选取得到。用 (5) 取 $\zeta_i=\eta_i-\eta_i^0$ 即得 $\|\eta_i\|^2\to\|\eta\|^2$，所以 $\eta_i\to\eta$ 强。

这证明 $h_g$ 在 $b A\Omega$ 上保持强收敛。此族复张成在 $b>0$ 部分稠密，按[弱读数稿末节](weak.md#去掉楔与外部坐标)的图逼近将 $\sqrt b$ 换为 $b$ 即可。由 $\|h_g\|\le\|g\|_\infty$ 延至所有强收敛列。对一般 $g\in C_b$，先用紧窗 $\chi_R$，$0\le\chi_R\le1$，零附近取一。对任一强收敛列，
$$
   \|(h_g-h_{\chi_Rg})\xi_i\|^2
             \le \|g\|_\infty^2
                  \langle\xi_i,(I-h_{\chi_R})\xi_i\rangle .
$$
右侧先取 $i$ 上极限再令 $R\to\infty$ 得零，由已证的 Schwartz 版本和极限空间中的总质量。对紧支连续函数用一致逼近。因此 $h_g$ 对所有有界连续剖面成立。最后按 $h_{e^{it\,\cdot}}=e^{itY}\mu(e^{it\,\cdot})$ 及 $e^{-itY}$ 保持强收敛，得到内部平面波乘子的强连续性。对紧支光滑 $g$ 作 Fourier 积分，配对和范数平方用单重和双重支配收敛，再用同样的去尾给 (1)。

**范围。** 本页没有以强收敛推出无界算子乘积的图收敛。在[调和波强连续性 (2)](strong.md)中，还要用质量能量等式才得到相应的质量一阶图结论。
