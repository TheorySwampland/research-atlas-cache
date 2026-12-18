# 有场双迹二阶矩对磁场的微分

沿用[挖孔稿 (1)–(4)](puncture.md)的尺度、符号和全部前提。另用[实背景 Ward (1)][ward]及[三次速度 (4)](strain.md)。下文只用两份有正距的截断应力，先在**同一距离**扣无场项。无需定义两应力在重合处的乘积。设
$$
  F_R(x)=f(x/\rho)\,\chi(x/(LR)),
$$
前者内零外一，后者在半径一内为一、半径二外为零，均光滑径向。以 $h=s/T,\ T=R^3 g_R$ 定义
$$
 \begin{aligned}
    \Gamma_h(x)&=\operatorname{Cov}_h(\mathcal D_h(x),\mathcal D_h(0)),\\
    A_R(h)&=\tfrac16\sum_x F_R(x)|x|^2(\Gamma_h(x)-\Gamma_0(x)),\\
    C_R(h)&=\tfrac16\sum_x F_R(x)|x|^2
                                \operatorname{Cov}_h(\sigma_x,\mathcal D_h(0)).
 \end{aligned}
$$
本页 $A_R$ 不是零场磁振幅。$R$ 确定两份截断和距离窗，微分 $h$ 时将它们全部固定。

## 结论

在任意固定正紧段 $s\in I$，存在 $c>0$ 使
$$
 \boxed{\begin{aligned}
           A_R'(h)&= C_R(h)+O((T/R)R^{-c}),\\
           C_R(h)&=-2U(h)+O((T/R)R^{-c}),\\
           A_R(h)&=\int_0^h -2U(y)\,dy+O(R^{-1-c}).
 \end{aligned}}                                                        \tag{1}
$$
这里 $U$ 只读[最近邻剪切](stretch.md)。第一式的系数一用到空间维数三。第三式不把固定 $R$ 的误差积分到 $s=0$。

## 另一端固定时的 Ward 式

记 $u=x/R$，取 $v(u)=f(Ru/\rho)\chi(u/L)v^b(u)$，其中 $v^b(u)=2u_b u-|u|^2e_b$。在[挖孔稿 (4)](puncture.md)的变源 $h_x(q)=(s+q\varphi(u))/T$ 下，$\varphi(u)=u_b$ 在速度支撑上。令
$$
  S(q)=R^3\sum_x\left[
       Dv(u):\operatorname{Cov}_{h(q)}(\mathcal T_{h(q)}(x),\mathcal D_{h(q)}(0))
       +\frac{q}{T}v_b(u)\operatorname{Cov}_{h(q)}(\sigma_x,\mathcal D_{h(q)}(0))
                                                  \right].
$$
则
$$
                              S'(0)=O(R^{-c}).                       \tag{2}
$$
这里 $\mathcal T$ 含 $I h_x\sigma_x$。正因把这项并入，应力以外只剩源梯度。

给出误差的取法。半宽 $\rho/10$ 的原点盒与速度支撑相隔固定比例的 $\rho$。先指定盒内自旋。对每个指定值，外侧保持给定实源，应用[实背景稿 (1)][ward]，速度按宽度 $a=c_1\rho$ 的光滑分片单位分解，取 $c_1$ 足够小。在一片上以 $a$ 为尺度，速度换成
$$
              (R/a)v(u)\times\text{该片权} ,
$$
此式使梯度及磁项的总和恰好对应 $R$ 单位，分片的导数相消。源换成 $(T_a/T)(s+q\varphi)$，各固定所需范数在 $|q|\le c_2/L$ 时有界。片数、速度乘数及其固定阶导数只付 $(LR/\rho)^C$。取 $\eta,\delta$ 充分小，仍有 $O(R^{-c_3})$ 总费用。把外插入中的未截断迹换成 $\theta$，由[挖孔 (2)](puncture.md)，同样付严格余幂。得到的外端只读原点盒以外。

需要说明与锚点作协方差时的 $R^3$ 放大。把锚点 $\mathcal D_{h(q)}(0)$ 先换成给定原点盒外的预测。其上确界至多 $C\rho^{-3}$，且只读邻接面。对外端应用上一段时，实际固定到含这张邻接面的闭盒，再对外界作条件期望即可，仍有上述间隔。因此与锚点的协方差乘 $R^3$ 只多付 $C(R/\rho)^3$。这里必须同时使用内预测和外条件 Ward，直接乘锚点的裸站上盖不能得到 (2)。

两次 $q$ 导数的上盖至多 $(LR/\rho)^{C'}$ 乘常数。各项中两枚端点可先在分离的半宽 $c_1\rho$ 盒内作带磁窗的条件预测，分别付 $C\rho^{-3}$ 和 $C\rho^{-3}$，或第二端为磁点时付 $Cg_\rho$。用[局部实源 (3)–(4)][source]及截断余项。外端测试按 $R$ 盒分块付固定次矩，点数、单位比和速度因子均只付所说的幂。先取 $\beta$ 使 (2) 所用的壳余量在 $\eta=\delta=0$ 时有严格余幂，再取 $\eta>0$ 足够小，最后取更小的 $\delta$。故用小负幂步长作一次差商给 (2)。本步骤只需有限阶上盖，和[挖孔稿 (4)](puncture.md)中可再缩小 $\delta$ 的选择相容。

## 中心反射给一半

微分以后，将源方向补成全格的 $z_b/R$。该方向的插入总乘 $1/T$，只对实际导数使用，不用它定义无限体积增长源。未补齐部分距两端至少 $LR$，由[正场赔率][mass]，误差是固定多项式乘 $e^{-cL}$。梯度打在外截断 $\chi$ 的项同样有此精度，因为两端本来就相距至少 $LR$。梯度打在内截断 $f$ 时的费用是[挖孔稿 (4)](puncture.md)乘 $(R/\rho)^2$，给严格负幂。

对称梯度只剩 $2u_b I$ 乘 $F_R(x)$。在均匀 $h$，令 $Q(x,z)$ 是对 $\Gamma_h(x)$ 在 $z$ 处作单位源微分，包含两端显式 $3h\sigma$ 的微分。由平移、中心反射及两端交换，
$$
      Q(x,z)=Q(x,x-z),\qquad
      \sum_z z_b Q(x,z)=\frac{x_b}{2}\,\Gamma_h'(x).
$$
即使 $x$ 有奇数坐标，$z\mapsto x-z$ 仍是格的双射。由 (2)，
$$
  \frac R T\sum_x F_R(x)
       \left[x_b^2\Gamma'_h(x)
           +(2 x_b^2-|x|^2)\operatorname{Cov}_h(\sigma_x,\mathcal D_h(0))\right]
                                              =O(R^{-c}).
$$
对 $b=1,2,3$ 求和，得到 (1) 第一式。此处若只微分 Gibbs 密度就会漏掉 $\Gamma'_h$ 的两份显式源项。

## 单端与剪切

在[三次速度 (4)](strain.md)中将截断提前到本稿的 $d$，误差仍由[挖孔 (2)](puncture.md)支付。补齐速度后，未把迹换成磁接触之前的式子是
$$
      \frac R T\sum_x x_1^2
         \operatorname{Cov}_h\left(B_{11}(0)+\mathcal D_h(0)/3,
                                               \sigma_x\right)=O(R^{-c}).
$$
无迹槽的和给 $4U/3$。对标量槽，立方对称使和为 $\tfrac23$ 乘 $C_R$ 的全格版本。外截断费用按正场指数尾。内截断可在半宽 $4\rho$ 盒对
$\mathcal D_h(0)$ 求一次源导数，源窗为 $(1-f(x/\rho))|x/\rho|^2$，在零点为零。给定外表后，[局部实源][source]给锚点与内磁和除 $T_\rho$ 的乘积及各自均值的界，其协方差至多 $C\rho^{-3}$。乘回单位再乘 $R/T$ 的误差至多
$$
      C(R/\rho)T_\rho/T\le C(\rho/R)^{2-\gamma_0}.
$$
得 (1) 第二式。

## 随场更换距离窗

由[挖孔稿 (1)](puncture.md)，$|A_R(h)|\le C/R$。事实上在距离 $a\le R$ 的二幂环带付 $C a^{-1}(a/R)^{2\alpha_0}$，远段付零场 $C/a$ 与有场指数尾。若 $R'\in[R,2R]$，同一 $h$ 在两个正紧段内，则
$$
                      |A_R(h)-A_{R'}(h)|\le C R^{-1-c}.            \tag{3}
$$
两份内窗只差在尺度 $\asymp\rho$，因 $2\alpha_0>1$ 在该处有余幂；外窗在 $\asymp LR$ 也有余幂。两窗公共段换壳时，一端付 $C d^{-3-\tau}$，另一端用分离小盒的预测，付 $C a^{-3}$ 或 $CR^{-3}$。带距离平方求和的代价至多 $C R^2 L^5 d^{-3-\tau}=O(R^{-1-c})$，由参数的足够小选取。故 (3) 成立。

在 $R_i=2^iR$，取 $h_i=s/T_{R_i}$。在 $[h_{i+1},h_i]$ 用同一份 $R_i$ 的 (1) 前两式积分，因 $T_{R_{i+1}}/T_{R_i}$ 有正常上下界，累积余项至多 $C R_i^{-1-c}$。在端点按 (3) 换窗。由 $A_{R_i}(h_i)\to0$、[剪切大小 (1)](strain.md)及[空间矩 (2)](weighted.md)，全部积分存在且允许求和。这就给出第三式。

[ward]: ../../20261212-ising-trace-ward/background.md
[source]: ../../20261212-ising-trace-ward/source.md
[mass]: ../../20261211-tangent-uniqueness/entropy/mass.md
