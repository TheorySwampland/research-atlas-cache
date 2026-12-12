# 任意有序高斯报告路径上的局部协方差缺口

用[稀疏比较](../thinning.md)的原格输入与[任意实场下的两点比较](variation.md)，不需数字表几何。写 $G_{ij}$ 为三维无限自由态的零场二点，$q_s=g_s^2$，滑动幂为 $1/2<a_0\le b_0<3/4$。固定非负光滑紧支非零体窗 $f$，在格宽分母 $S=kR$ 上的外场为 $\pm h$，即 $\pm X_S(f)$ 的真实倾斜。以 $\mathcal I$ 表任意有限观测集，每个原站读一次。两端各有
$$
             Z_j=t\tau_j+\sqrt t\,G'_j,\qquad
     t=\frac{\epsilon}{k^3 q_k},\quad j\in\mathcal I ,
$$
其中 $G'_j$ 为独立于原站的独立标准高斯。只要求两份报告边际有序耦合。给出 $Z^-\le Z^+$ 后，按任一逐坐标非减的分段线性路径 $z$ 从前者走到后者，路径可根据两端记录和额外信息选择。$C_{lj}(z)$ 为**正端**原图加场 $z$ 后的截断二点。

**结论。** 任意固定格点 $l$、任意 $J_l\subset\mathcal I$ 满足 $c_*k\le |j-l|_\infty\le C_* k$，有
$$
 \boxed{\qquad
  E\sum_{j\in J_l}\int (G_{lj}-C_{lj}(z))\,dz_j
                  \le C\epsilon^{1+1/14} g_S ,
        \quad 0<\epsilon\le\epsilon_0,\quad R\ge\epsilon^{-1}.
 \qquad}                                                            \tag{1}
$$
$c_*>0,C_*<\infty$ 固定。$k$ 被固定常数上盖时，左端还准许 $j=l$ 及任意近距，常数可依赖该上盖。这里 $G-C\ge0$。不要求沿途的 $z$ 另有高斯分布，也不要求正条件响应有逐记录的下界。

## 小盒独立噪声下的似然

先取 $1\le d\le S$，$U\subset\mathcal I$ 位于以 $l$ 为中心半宽 $d$ 的格盒，$r=t d^3q_d$，$\lambda=g_S/g_d$。在 $U$ 上以纯噪声 $Q=N(0,tI)$ 作参考，两端实际报告律记为 $\nu_\pm=\Lambda_\pm Q$。若 $r\le c$，则
$$
      \|\Lambda_+-\Lambda_-\|_{2,Q}\le C\lambda\sqrt r,\qquad
      \|\Lambda_+-1\|_{2,Q}\le C(\lambda\sqrt r+r).                 \tag{2}
$$
事实上，对任意原站有号权 $\pi$，其高斯似然为
$$
      \Lambda_\pi(z)=\int\exp(z\cdot\tau-t|U|/2)\,d\pi(\tau).
$$
按两份独立积分变量求高斯积，展开 $\exp(t\sum_{j\in U}\tau_j\tau'_j)$ 得
$$
   \|\Lambda_\pi\|_{2,Q}^2
     =\sum_{m\ge0}\frac{t^m}{m!}
          \sum_{j_1,\ldots,j_m\in U}
         \left|\pi(\tau_{j_1}\cdots\tau_{j_m})\right|^2 .
$$
同站可重复，故这里保留对角项 $G_{jj}=1$。由 $4b_0<3$，
$$
      \sup_i\sum_{j\in U}G_{ij}\le C d^3q_d,\qquad
      \sup_i\sum_{j\in U}G_{ij}^2\le C d^3q_d^2.                  \tag{3}
$$
对正端用[正场部分配对 (5)](../thinning.md)。每个未配标付 $C_f g_S$，每条配对边付 $G$。平方后用配对数乘平方和。部分配对数至多 $C^m\sqrt{m!}$，每个固定配对的全部平方求和由 (3) 控制。奇数阶至少一个未配标，故第 $m\ge1$ 阶至多 $(C r)^m$，奇数阶再乘 $\lambda^2$。负端由翻号处理。差只剩奇数阶，得 (2)。

## 线性预测余项

写 $m_l^U(z)$ 为正端只在 $U$ 加场 $z$ 后的均值，$C_{lj}^U$ 为相应截断二点。设
$$
              H_l(z)=\sum_{j\in U}G_{lj}z_j-m_l^U(z).
$$
由任意实场二点上盖，
$$
             0\le\partial_j H_l=G_{lj}-C_{lj}^U\le G_{lj}.
$$
有
$$
       0\le E_{\nu_+} H_l-E_{\nu_-} H_l
                     \le C r g_S(\lambda+\sqrt r).                 \tag{4}
$$
为证上盖，先在真实正端 $\nu_+$ 估计。未加入报告时，正场 GKS 与[单点上盖 (6)](../thinning.md)给
$$
          0\le G_{lj}-C_{lj}^U(0)\le C g_S^2 .
$$
这里 $C_{lj}^U(0)$ 指附加场向量为零。按精度从零到 $t$ 揭示 $U$ 上各标，后验均值对布朗创新的系数是对应截断二点，见[条件公式](../../fk/reveal.md)。故全协方差分解与 (3) 给
$$
   0\le E_{\nu_+}(G_{lj}-C_{lj}^U)
       \le C g_S^2+t\sum_{v\in U}G_{lv}G_{jv}
       \le C q_d(\lambda^2+r).
$$
将导数平方换回 $Q$，由 (2) 与导数的逐点上盖，
$$
 E_Q|\partial_j H_l|^2
     \le C G_{lj}q_d(\lambda^2+r)
                         +C G_{lj}^2(\lambda\sqrt r+r).
$$
高斯 Poincaré 及 (3) 给
$$
    \operatorname{Var}_Q H_l
         \le t\sum_{j\in U}E_Q|\partial_j H_l|^2
         \le C r q_d(\lambda^2+r).
$$
在与 $\Lambda_+-\Lambda_-$ 配对前可把 $H_l$ 在 $Q$ 下中心化。再用 (2) 即得 (4)。这一步避免对带噪观测似然的倒数作上盖。非负性由两端记录有序。

## 截取局部并扩大路径上的账目

取 $D=\epsilon^{-1/7}$，$d=\lceil D k\rceil$，$U=\mathcal I\cap\{|j-l|_\infty\le d\}$。令 $\epsilon_0$ 足够小使 $d\ge10C_*k$，$d\le S$。对 $j\in J_l$，删去 $U$ 外报告只改动远场，按[两站比较 (3)](variation.md)得到逐点上盖
$$
          |C_{lj}(z)-C_{lj}^U(z_U)|\le C g_k g_d .
$$
有号外场的删去可经过两者逐点最大值作两次有序比较。对 $k$ 有界的近点用同式调常数，重合时只需单点均值差。于是
$$
 \sum_{j\in J_l}\int(G_{lj}-C_{lj}(z))\,dz_j
   \le H_l(Z_U^+)-H_l(Z_U^-)
                       + C g_k g_d\sum_{j\in J_l}\Delta Z_j .
$$
这里使用了 $H_l$ 逐站递增。即使 $J_l$ 只含少量输入，也能把其非负支出放宽到整盒的势差。由端点边际 $E\Delta Z_j\le C t g_S$、$|J_l|\le C k^3$，结合 (4) 后右端期望至多
$$
        C\epsilon g_S\left[
              g_d/g_k+(r/\epsilon)(\lambda+\sqrt r)\right].
$$
滑动幂给 $g_d/g_k\le C D^{-1/2}$，$r\le C\epsilon D^2$，$\lambda\le C(D/R)^{1/2}$。代入上述 $D$ 及 $R\ge\epsilon^{-1}$，方括号至多 $C\epsilon^{1/14}$。这证明 (1)。

本文只对实际外场报告的两端差收费。任一条路径上各次插值的场并非真实报告样本，用后验的平均协方差下盖直接替换那些插值是不够的。[整胞传回](cell.md)需要的正是 (1) 这种对任意路径的上盖。
