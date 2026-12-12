# 选择一条共形切线与选择全部格距

采用[单距离比较](angle.md)、[相对零点 (1)–(2)](relative.md)、[二点斜率 (1)–(5)](slope.md)及原稿的候选前提。尺度固定切线的共形协变引用 t16w [共形提升][ward]与[适用范围][scope]，与非高斯及 OS 输入分开。本文的单条选择只指固定临界模型的一条方差归一的尺度固定切线。不称已证存在，不要求格上纯幂，也不把单条选择写成原题全结论。

## 一枚检测点只需接近最佳

沿用[单距离 (1)](angle.md)，
$$
 \begin{aligned}
       \theta&=\sqrt{1-L^2},\qquad h=\sqrt{1+L^2}-1,\qquad
       z_L=e^{\theta P_Y}v_Y/\|e^{\theta P_Y}v_Y\|,\\
       X&=Y_{[L]},\qquad p_L(Y)=|\langle u_h,z_L\rangle|^2/K_Y(L),\\
       U_X(\gamma)&=\frac2\pi\int_0^{\pi/2}
                     (2\cos t)^\gamma K_X(2\cos t)\,dt .
 \end{aligned}
$$
在上述输入下，存在一条尺度固定切线，等价于下述条件，
$$
 \boxed{\quad
     \exists\,Y_j,\ L_j\downarrow0,\qquad
       \limsup_j\lambda_{Y_j}<3/2,\qquad
       \liminf_j\left[p_{L_j}(Y_j)-
          \min_{\gamma\in[2\alpha,2\beta]}
                    U_{(Y_j)_{[L_j]}}(\gamma)\right]\ge0 .
      \quad}                                                        \tag{1}
$$
这里 $Y_j$ 可任意变化。仅此处若使用变化起点，需 10 [移动图核 (2)–(3)][moving]。若有一条固定的起始 $X$，可取 $Y_j=X_{[1/L_j]}$，证明不需此项输入。

充分性取 $X_j\to X$、$\lambda_{Y_j}\to d$ 及实现最小的 $\gamma_j\to\gamma$ 的子列。由滑动幂及 $\gamma-2\beta>-1$，连续性给 $U_{X_j}(\gamma_j)\to U_X(\gamma)$。[相对零点 (2)](relative.md)使 $d=\gamma$ 且 $V_X(\gamma)=0$。故 $X$ 整场尺度固定，维数为 $\gamma/2$，见[长度投影 (1)](project.md)。反向取该固定点 $Y$，则 $p_L=1$，$\lambda=2\Delta\in[2\alpha,2\beta]$。$U_Y(\gamma)$ 是零均值随机量 $\log(2\cos t)$ 在参数 $\gamma-2\Delta$ 的指数矩，最小值一。

若只寻找单条固定点，也可以令 $\nu$ 为[二点斜率](slope.md)的根，在 $\nu$ 的任一全局极值点 $X$ 上证明
$$
             \limsup_j\lambda_{X_{[1/L_j]}}<3/2,\qquad
             \limsup_j p_{L_j}(X_{[1/L_j]})\ge1 .
$$
这是充分条件，因为此处 $\dot\nu(X)=0$ 且[相对零点 (2)](relative.md)中的比较指数可直接取 $\nu(X)$。不要求 $\nu(X)$ 在磁滑动指数区间内。

## 一份不变概率

设 $\mu$ 为任意伸缩不变概率，只用实际归一磁切线。这样的概率由紧流沿正向时间取平均抽列得到。置 $a(X)=M'_X(\nu(X))>0$ 如斜率稿。若 $\lambda_Y\le3/2-\epsilon_0$ 在 $\mu$ 几乎处处成立，则有
$$
 \boxed{\quad
    \liminf_{L\downarrow0}\int
        \frac{1-p_L(Y)}{a(Y_{[L]})}\,d\mu(Y)
                 \ \ge\ c\int E(X)\,d\mu(X).
       \quad}                                                       \tag{2}
$$
若 $\mu$ 给非固定集正质量，右端严格正。更直接地，可在每个固定 $X$ 上应用[相对零点 (2)](relative.md)的 $V_X$ 项。确实固定一列 $L_j$，换元 $Y=X_{[1/L_j]}$，对几乎每个 $X$ 在全部可数项上首谱有要求的上盖。抽取实现下极限且首谱收敛的子列后，逐点下盖为
$$
      \dot\nu(X)+\frac{c}{a(X)}V_X(\nu(X)).
$$
第二项逐个非固定点严格正。左端被积函数由[相对零点 (1)](relative.md)有共同下界，故 Fatou 可用。$\int\dot\nu\,d\mu=0$ 用有限测度及不变性。严格性即使不先核实 $V_X$ 的跨切线可测性，也可用左端下极限减 $\dot\nu$ 的可测非负差。对 $E$ 的严格性也可将 $\mu$ 限到非固定集，用 02 [排除零值][balance]的最后一步，需要其单切线选择前提。

因此在**任一**这样的概率上，只须 (2) 左侧非正便得一条尺度固定切线。存在这样一份概率且下极限非正也是必要的，固定点的 Dirac 概率即是。这没有排除初始格距轨道的其他聚点。

## 不限制首谱的有号平均

再记 $s_n=2^{-n}$，$L_n=\sqrt{2s_n-s_n^2}$，$X_n=Y_{[L_n]}$，$\lambda=\lambda_Y$，
$$
  D_n^2=(2L_n^2)^\lambda K_Y(L_n)\|e^{(1-s_n)P_Y} v_Y\|^2,\qquad
  R_n=\frac{D_n^2+s_n^{2\lambda}}{D_n^2 p_{L_n}(Y)+s_n^{2\lambda}} .
$$
任意固定 $p>0$，令 $f_n(Y)=(R_n^p-1)/a(X_n)$。对任何固定 $n_0\ge2$，
$$
 \boxed{\qquad
   \liminf_{N\to\infty}\frac1N\sum_{n=n_0}^N
                   \int f_n\,d\mu\ \ge\ c_p\int E\,d\mu .
       \qquad}                                                      \tag{3}
$$
这里去掉了 (2) 的首谱前件。特别，当只求一条尺度固定切线时，可只要求存在任意伸缩不变概率使 (3) 左边非正。

另有供完整 C 使用的版本。若 C 失败，取 02 [原格回归][balance]的测度 $m$，任取非负可积 $W$，则
$$
 \boxed{\quad
   \liminf_{N\to\infty}\frac1N\sum_{n=n_0}^N
         \int \max(f_n(Y),-W(X_n))\,dm(Y)
                   \ \ge\ c_p\int E\,dm>0 .
       \quad}                                                       \tag{4}
$$
故若能对这份 $m$ 取得左边非正即得 C。$\mu$ 和 $m$ 的量词不同，后者来自原格，允许总质量无限。$W$ 可取任意足够可积的上盖，不能在无穷测度上直接换为正常数。

## (3) 和 (4) 的证明

只证 (4)，(3) 取有限不变概率并用足够大常数去掉下截断。同[回归平均 (3)–(5)](return.md)，先处理 $\{b(Y)=0\}$ 有正质量的情形。由[单距离 (2)](angle.md)，此时 $p_{L_n}=O(s_n^{2\eta})$，又 $D_n^2\ge c s_n^{\lambda-\alpha}$，故 $R_n^p$ 一致指数增长。其余情形有 $m\{|b|<\epsilon\}\to0$。

仍按回归平均稿定义坏集，使用 $(R_j^p-1)_+$，在好项上仍得该稿 (3) 的历史上盖。确实 $D_j^2 p_{L_j}=|\Phi_Y^0(s_j)|^2$ 由[正高度读数](branch.md)及 (2) 的换高度步骤一致有界。对固定起始 $X$ 取 $Y=X_{[1/L_n]}$，历史条件正是 $X'=X_{[1/\sqrt2]}$ 的检测列。若同时 $|b(Y)|\ge\epsilon$，沿好项由[斜率 (3)](slope.md)及 $R_n^p-1\ge p(1-1/R_n)$ 得
$$
       \liminf f_n(X_{[1/L_n]})
                       \ge p\dot\nu(X)+c_p E(X).
$$
这里 $1/R_n-p_{L_n}\to0$，因分子中的检测量有界，分母 $D_n^2$ 在该列由非零幅度及弱下盖一致离零。最后一条也可反证，若某子列 $D_n\to0$，取末端收敛子列，弱极限为零但磁零点系数非零。

斜率稿 (2) 给上式右边可积且导数积分为零。好项上将其与截断读数之差的正部按 $p|\dot\nu|+c_p E+W$ 支配。其余项如回归稿 (4) 用共同有界下盖计数，因 $a$ 有界且离零，正部历史费用至多共同常数乘 $\int\max(f_j,-W)+\int W$。同稿取极限即得 (4)。本页提出的反向估计均尚未解决。

[ward]: ../../20261211-conformal-locality/ward/sum.md
[scope]: ../../20261211-conformal-locality/result.md
[moving]: ../../20261211-ising-c4-10-replica-coupling/orbit/moving.md
[balance]: ../../20261211-ising-c4-02-entropy/front/balance.md
