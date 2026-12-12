# 热尺度和白噪声的严格分支

采用[双臂乘积](../thermal/product.md)、[热级数](thermal-series.md)及[真实窗口](thermal-window.md)。记
$$
   p_s=P(1,s),\qquad \mathcal T_s=s^3p_s,\qquad
   H_R=\sum_{\substack{1\le s\le R\\s\ \mathrm{dyadic}}}s^3p_s^2,
   \qquad \lambda_R=\sqrt{\frac{R^3p_R^2}{H_R}}.
$$
固定在原无限格临界零场自由态。每站取一个正坐标方向的键能量
$$
   e_x=\sigma_x\sigma_{x+e_1}-G(e_1),\qquad
   D_R=\sum_{|x|_\infty\le R} E e_0 e_x,\qquad
   Y_R(f)=\frac{\sum_x f(x/R)e_x}{\sqrt{R^3 D_R}} .
$$
可把每站换成三个正方向的能量和，同时用对应 $D_R$ 归一。以下全程有
$$
                   D_R\asymp H_R,\qquad 0<\lambda_R\le C,            \tag{1}
$$
因为远处的两键协方差可比于 $p_{1+|x|_\infty}^2$，有界距离上用非负性和对角方差。特别地，$\mathcal T_R/\sqrt{R^3 D_R}\asymp\lambda_R$。

**结论。** 对任一发散半径序列，磁场 $X_R$ 采用题面的方差规范。

* 若 $\lambda_R\to0$，则 $Y_R$ 在 $\mathcal S'$ 和全部 Schwartz 混合矩中趋于单位高斯白噪声。沿任意同时给出磁切线的子列，极限的热场与磁场独立。
* 若 $\lambda_R$ 一致离开零，任取两枚非零非负紧支光滑测试，$Y_R$ 在这两枚测试间的协方差均一致有正下界，包括支撑分开的情形。任取一枚这类热测试和两个同类磁测试，三者的混合矩也一致有正下界。热场的所有切线均非白，且不与相应磁场独立。

因此排除全部独立白噪声切线，等价于 $\sup_R H_R/(R^3p_R^2)<\infty$，也等价于某个 $\epsilon>0$ 使
$$
                 P(r,R)\gtrsim (r/R)^{3/2-\epsilon}
                               \qquad(1\le r\le R).                 \tag{2}
$$
方向由准乘性 $P(r,R)\asymp p_R/p_r$ 和 $H_{2s}-H_s\asymp s^3p_s^2$ 的几何级数判别直接得到。这里尚未证明 (2)。

## 有限阶接触与高阶余项

设 $S=\sum_x f(x/R)e_x$，先取 $f$ 有界且支在固定紧集。$k=2,3,4,5$ 时，
$$
             |\kappa_k(S)|\le C_{k,f} R^3 H_R\,\mathcal T_R^{k-2}.  \tag{3}
$$
确实，按 $k$ 个标号的直径（加一）分二幂层 $s\lesssim_f R$，用[热级数 (5)](thermal-series.md)的 $C_k p_s\tau$ 上盖。对每棵树，固定原始标签位置，余下 $k-1$ 枚沿树边求和。每条腿的和至多 $C s^3p_s$，因 $p_r/p_s\lesssim(s/r)^d$，$d<5/2$。于是该层至多
$$
            C_{k,f} R^3 p_s (s^3p_s)^{k-1}
                   = C_{k,f} R^3 s^3p_s^2 \mathcal T_s^{k-2}.
$$
由 $\mathcal T_s\lesssim_f\mathcal T_R$ 得 (3)。另外，热级数 (1) 在 $|z|\mathcal T_R\le c_f$ 内给
$$
  \log E e^{zS}=\sum_{k=2}^5\frac{z^k}{k!}\kappa_k(S)
                                      + O_f((|z|\mathcal T_R)^6).  \tag{4}
$$
理由是除掉低阶指数后的全纯函数在零点取一，在原圆盘与一相距至多 $1/2$，且前五阶导数为零，在缩小的圆盘上取对数即可。多方向组合的版本对三个键方向的和同样成立。

## 接触主导时的联合极限

设 $\lambda_R\to0$。对任意固定 $0<a<1<A$，
$$
             \sum_{aR\le |x|_\infty\le AR} E e_0e_x
                         \lesssim_{a,A} R^3p_R^2=o(D_R).
$$
所以在固定有限宏观距离内，位移协方差除以 $D_R$ 后的质量集中到零点，且单位盒内总质量为一。卷积即得 $\operatorname{Var}Y_R(f)\to\int f^2$。将 $z=u/\sqrt{R^3D_R}$ 代入 (3)–(4)，任意固定复 $u$ 的紧集上，
$$
              E e^{uY_R(f)}\ \longrightarrow\
                           \exp\left(\frac{u^2}2\int f^2\right).
$$
三至五阶费用至多 $C_f\sum_{j=1}^3(|u|+1)^5\lambda_R^j$，余项 $O_f((|u|\lambda_R)^6)$。这也处理任何固定线性组合。对任意固定磁窗单项式 $B=\prod_j X_R(f_j)$，由[热级数 (10)](thermal-series.md)，
$$
          \frac{E[B e^{uY_R(f)}]}{E e^{uY_R(f)}}=E B+O_{f,B,u}(\lambda_R)
$$
在复紧集上一致，误差常数只依窗口和固定次数。取各阶导数得全部联合矩的因子分解。磁矩的唯一性来自 Wick，高斯矩也确定分布。

若 $\lambda_R$ 一致离开零，对任意两个固定正半径分开的热测试平台，(1) 中的逐点双臂乘积下界给归一协方差至少 $c\lambda_R^2$。一热两磁用三处彼此分离的正平台，[双臂分离 (1)](../thermal/separation.md)给各项至少 $c q_Rp_R$，归一后总和至少 $c'\lambda_R$。其余求和项均由 GKS 非负。于是第二个分支成立。

对两种分支以及任意原列，(3)–(4) 都给每个边长 $R$ 盒内、有界权且按 $\sqrt{R^3D_R}$ 归一的热测试以一个双侧指数矩上盖，允许带符号，常数只依权的上限。平移小盒求和并用 Minkowski 不等式给 Schwartz 测试的一致各阶矩和一致尾部截断。二阶连续半范数界经 Hermite 基的负阶范数求和给 $\mathcal S'$ 紧性。这也核实了上述各阶矩的传递和任意原列都有收敛子列。

## 一个绝对幂改进

实际窗口和已知的自发磁化均场下界还给
$$
                 p_R\gtrsim \chi_R^{-1}\gtrsim R^{-2+\eta}          \tag{5}
$$
其中 $\eta>0$。确实，对 $t=c/\mathcal T_R$，$c>0$ 小固定，[全正臂的温度稳定性](thermal-window.md)给 $m_{\beta_c+t}(0+)\le C g_R$。由[均场下界，定理 4.1 (1)][sharp]，左边至少 $c'\sqrt{t}$，故 $R^3p_R q_R\gtrsim1$。再用[磁量的相对严格幂](../rigidity/upper.md)得到 (5)。这是固定起点的指数上盖，不能将中间任意盒宽的 $P(r,R)$ 擅自改成同一幂。

[sharp]: https://www.unige.ch/~duminil/publi/2016EMS_proceedings.pdf
