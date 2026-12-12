# 双层报告应力迹的完整协方差积分

ising-04，Lacia。沿用 [应力迹](trace.md) 的三维临界磁切线 $X$，任意固定正单位及剂量 $t>0$。$Q$ 是两份单层白报告密度平方重权的自由耗尽局部极限，$\Theta_z=J_z(x-z)$，$W=E-e-4p/3$。使用该稿及 [仿射稿](affine.md)、[双层面积分块](../gradient/layer.md) 的候选输入，不假定压强可微。下述 $\Theta$ 是固定剂量下的报告读数。

## 陈述

对任一 $t>0$，
$$
     \boxed{\quad C_\Theta(z)=\operatorname{Cov}_Q(\Theta_0,\Theta_z)
              \in L^1(\mathbb R^3),\qquad
             \int_{\mathbb R^3} C_\Theta(z)\,dz=\frac94 W.\quad}    \tag{1}
$$
更一般，设 $F$ 是中心在零、正交不变、在 $Q$ 下可快速局部化的标量读数，$F_z$ 为平移，且 $C_F(z)=\operatorname{Cov}_Q(F,F_z)$ 绝对可积。则
$$
          \boxed{\qquad
          \int\operatorname{Cov}_Q(\Theta_z,F)\,dz=[x,F].
          \qquad}                                                   \tag{2}
$$
左侧绝对可积，右侧为 [谱稿 (6)](spectrum.md) 的仿射配对。特别当 $S=S(0)<\infty$，取 [增益稿的读数](trace.md#增益与剪切正交) $B_z$，迹与增益的积分协方差矩阵为
$$
                      \begin{pmatrix} 9W/4&3E/2\\3E/2&S\end{pmatrix}.
                                                                    \tag{3}
$$
[等号判据](strict.md) 于是可表述为该矩阵在有限 $S$ 时的奇异性。只用无平均模式的响应时不必先证明本页。

## 不变部分

取边长 $L$ 的中心立方 $D$，$L\ge4$。以 $\mathcal D$ 表相对熵，$Q_D=p_D^2\gamma_D/Z_D$。先证
$$
                    \mathcal D(Q|_D\,\|\,Q_D)\le C L^2.             \tag{4}
$$
在大盒 $D'$ 自由耗尽前，由 [双层稿](../bilayer.md)，相应报告由两份磁场在 $D$ 上的限制加独立白噪声给出。在 $D'$ 内去掉 $D$ 外紧邻宽二的一圈竖键，记删前、删后双层磁律为 $\pi_{D'},\widetilde\pi$。删前对删后的相对熵至多为删前该圈作用的均值，因为补回后配分非减。由 [逐点竖键均值上盖 (8)](../gradient/layer.md) 为 $O(L^2)$。另一方面，在 $\widetilde\pi$ 下还有圈外耦合，圈外与 $D$ 之间隔开固定距离。由 [面积分块 (9) 的分隔面论证](../gradient/layer.md#分块的面积代价)，未耦合两层在 $D$ 与圈外的联合律相对两边边际的乘积，密度上下界为 $\exp(\pm C L^2)$。这里只沿包住内盒的面分片，与外域体积无关。故分别把两边各自的竖键指数加回，再归一，$\widetilde\pi|_D$ 对 $\pi_D|_D$ 的密度有同型上盖。先用相对熵在限制时不增，再加此对数密度上盖，得 $\pi_{D'}|_D$ 对 $\pi_D|_D$ 的面积熵界。加噪不增相对熵，最后以局部密度弱收敛和相对熵下半连续得 (4)。

令 $A$ 为任一平移不变事件，$Q(A)=a>0$，$\rho=Q(\cdot\mid A)$。按二元混合的相对熵公式，
$$
              a\,\mathcal D(\rho|_D\,\|\,Q_D)\le C L^2+\log 2 .
$$
仍记 $T_s X=e^{3s/2}X(e^s\cdot)$，用 $L_{s,D}$ 表单层信号 $\sqrt t\,T_s X$ 的白噪声对数密度。由相对熵变分式，
$$
       2E_\rho(L_{s,D}-L_{0,D})
          \le \log\|p_{s,D}\|_2^2-\log Z_D+
                                \mathcal D(\rho|_D\,\|\,Q_D).
$$
除以体积取极限，左侧为 $2 f_\rho(s)$，右侧为 $(e^{3s}-1)P(t)$。这里与 [仿射稿 (8)](affine.md#固定输入的对数似然密度) 同理，
$$
   f_\rho(s)=\lim_D |D|^{-1} E_\rho(L_{s,D}-L_{0,D}),\qquad
   f'_\rho(0)=3c+E_\rho\Theta_0,\qquad
   c=\lim_D|D|^{-1}E_{\gamma_D}L_{0,D}.
$$
核对输入条件时只把 $\rho$ 用在期望外层。该稿逐格替换的每项绝对误差在 $\rho$ 下至多是 $Q$ 下的 $a^{-1}$ 倍，附加独立白噪声亦同。扣纯噪声后空间平移平均只需 $\rho$ 平稳，格网方向另作均匀平均。固定局部截断的 $E_{T_{-s}\rho}\Theta_0$ 在 $s=0$ 连续，由 $T_{-s}\rho\le a^{-1} T_{-s}Q$ 的局部二次密度上盖、白噪声下刚体及伸缩的强连续性和快速局部逼近。因而沿参数积分的证明可直接用到一阶，无须对 $\rho$ 作二次微分，也没有对其条件密度另作下盖。

两端在零取等，故 $3c+E_\rho\Theta_0=3P(t)/2$，与 $A$ 无关。取 $A$ 为全空间再作比较，可知 $\Theta_0-E_Q\Theta_0$ 在平移不变子空间上的投影为零。

## 去掉零频限制

由平移的强连续酉表示，$C_\Theta(z)=\int e^{ik\cdot z} d\nu(k)$，$\nu$ 是有限正测度。上节给 $\nu(\{0\})=0$。由 [应力迹 (5)](trace.md)，对任意 $f=\operatorname{div}v$，$v$ 光滑紧支，
$$
                      L^3\int|\widehat f(Lk)|^2\,d\nu(k)\le C_f
                                \qquad (L\ge1).
$$
在单位频率环带取有限个这样的窗，平方和有正下界。例如取一枚充分窄的光滑概率窗的三个偏导。于是 $\nu\{r/2\le|k|\le r\}\le C r^3$ 对 $0<r\le1$ 成立。逐半求和及无原子给 $\nu(B_r)\le C' r^3$。再由快速 Fourier 尾及 $\nu$ 有限，上式对**任意**光滑紧支 $f$ 都成立。

由 $Q$ 反射正性及 $\Theta$ 的正交不变性，
$$
                 C_\Theta(z)\ge -C_N(1+|z|)^{-N},\qquad N<\infty.
$$
确实，将两枚居中的读数在半径 $|z|/4$ 的球内作协变逼近，沿中垂面反射。这说明负部可积。取非负非零光滑紧支 $f$，则
$$
      \int C_\Theta(z)\int f(y)f(y+z/L)\,dy\,dz
                        = L^3\int|\widehat f(Lk)|^2\,d\nu(k).
$$
左侧负部有统一上盖，非负权逐点趋于 $\int f^2$。对正部用 Fatou 得正部也可积。最后回到非零散度窗，用 [应力迹 (5)](trace.md) 和支配收敛即为 (1)。

## 任一可积标量的响应

对 $F$ 减去均值。正交平均可使局部逼近也是标量。沿两心中垂面作反射 Cauchy，和 [应力迹稿的最后一节](trace.md#增益与剪切正交) 一样，混合协方差可分别用
$$
   \big(|C_F(z)|+C_N(1+|z|)^{-N}\big)^{1/2}
   \big(|C_G(z)|+C_N(1+|z|)^{-N}\big)^{1/2}
                    + C_N(1+|z|)^{-N}
$$
上盖，$G$ 可为 $\Theta$ 或自旋二的 $T^0$，后者取张量分量的共同上盖。因此两组混合协方差绝对可积，剪切一组的积分由旋转不变性为零。

对 $v_L(x)=L v(x/L)$，取 $f=\operatorname{div}v\ne0$。用 [应力迹 (4)](trace.md)，
$$
    \lim_L L^{-3} E_Q U(v_L)\int f(z/L)F_z\,dz
      =\tfrac13\int f^2\ \int\operatorname{Cov}_Q(\Theta_z,F)\,dz .
$$
这里 $F$ 平均的归一化二次范数有界，由 $C_F$ 可积。另一方面按 [谱稿 (6)](spectrum.md) 逐档配对，扣常平移后 $[v_L,F_z]=[\nabla v(z/L)x,F]+O(L^{-1})$。标量对正交不变，故 $[Dx,F]=(\operatorname{tr}D)[x,F]/3$。比较两式即得 (2)。取 $F=B_0$，由 [应力迹 (2)](trace.md) 的位移增益配对得 $[x,B_0]=3E/2$，取极限时按快速局部化或用紧支截断速度直接计算。得 (3)。

**范围。** 这里消去的是 $\Theta_0$ 的平移不变部分，并未声称整个 $Q$ 遍历。证明不涉及 $t$ 的二阶响应，不推出一般的 $S(0)=\partial^2_{\log t}P(t)$。
