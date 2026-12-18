# 沿一条直线按临界维数选站

用[固定端的全距候选][full]、[有号磁投影 (3)][odd]、[正源损失 (1)、(3)][loss]、[三次能量 (3)][energy]和各自前提。本组稿件只在原格的临界无限自由态取边际。令 $\ell$ 为[无穷远磁荷 (2)][charge]，$G(x)=E\sigma_x\sigma_0$，$g_r^2=G(r e_1)$，$1/2<\Delta<3/4$。只需知道 $g_{cr}/g_r\to c^{-\Delta}$ 及所引输入，不预设振幅极限。本组 $m$ 是每层分支数。

## 格上集合

固定充分大的整数 $m$，令
$$
     b=m^{1/\Delta},\quad L_j=\lfloor b^j\rfloor,\quad N_j=m^j,\quad
      D_j=\left\{\left(\sum_{\nu=1}^j d_\nu L_\nu\right)e_1:
                               0\le d_\nu<m,\quad d_\nu\in\mathbb Z\right\}.
$$
$D_0=\{0\}$，$|D_j|=N_j$，$D_{j+1}$ 是将 $D_j$ 平移 $lL_{j+1}e_1$ 的 $m$ 份互离并，$0\le l<m$。因为 $b/m\to\infty$ 当 $m\to\infty$，每份直径至多 $2m L_j$，相邻两份间距至少 $L_{j+1}/2$。令
$$
   S_j=\sum_{x\in D_j}\sigma_x,\quad
           a_j=N_j g_{L_j},\qquad H_n=\sum_{0\le j<n} a_j^2 .
$$
$a_{j+1}/a_j\to1$，并且 $a_j/(L_j^\Delta g_{L_j})\to1$。这是选取 $b$ 的理由，$H_n$ 是否发散尚未给定。

实场或复场只加在 $D_j$ 上。记
$$
     Z_j(z)=E e^{zS_j},\qquad
          q_j(z)=\frac{\ell(e^{zS_j})}{N_j Z_j(z)},\qquad
          p_j=-[z^3]q_j(z).
$$
对 $z=\infty$ 取全体 $D_j$ 钉正，$q_j(\infty)$ 是这份条件测度的磁荷除以 $N_j$。令 $\tau_j$ 为 $Z_j$ 在正虚轴上首个零点的高度。

## 三次项的逐层增量

存在仅由固定端磁四点、$m$ 和 $\Delta$ 决定的正常数 $\Gamma_m$ 使
$$
  \boxed{\displaystyle
      \gamma_j=\frac{p_{j+1}-p_j}{a_j^2}\longrightarrow\Gamma_m\in(0,\infty).
       }                                                              \tag{1}
$$
给出直接积分。以独立均匀数字 $d_i\in\{0,\ldots,m-1\}$ 作随机点
$$
       Y=\sum_{i\ge0} d_i b^{-i} e_1.
$$
取三份独立点 $Y_1,Y_2,Y_3$，事件 $E_*$ 表示三个首位数字不全相同。用固定端轴距一的规范，$K_*(x,y,z)$ 是在 $x,y,z,\infty$ 的**负四阶累积量**，无穷远点按 $|w|^{2\Delta}\sigma(w)$ 读取。则
$$
                    \Gamma_m=\tfrac16 E\!\left[
                         {\bf1}_{E_*} K_*(Y_1,Y_2,Y_3)\right].        \tag{2}
$$
这里 $Y$ 的支持维数是 $\log m/\log b=\Delta$。没有将原场直接限制为这张集合上的可积磁函数。

确实，原格上置
$$
    K(x,y,z)=G(x-y)+G(y-z)+G(z-x)-\ell(\sigma_x\sigma_y\sigma_z).
$$
有 $0\le K\le2\min(G(x-y),G(y-z),G(z-x))$，见[三次能量稿 (3)][energy]。在 $p_{j+1}$ 的三点求和中，首位数字相同的部分精确给 $p_j$，因为 $p_i=(6N_i)^{-1}\sum_{D_i^3}K$。故
$$
   \gamma_j=\frac{a_{j+1}^2}{6a_j^2}
          E\left[{\bf1}_{E_*}\frac{K(x_1,x_2,x_3)}{g_{L_{j+1}}^2}\right],
$$
$x_i$ 为 $D_{j+1}$ 上独立均匀点，按高位到低位取同一批数字。$x_i/L_{j+1}\to Y_i$ 几乎处处成立，三极限点几乎处处互异。在这类互离位置，先将远根限制在固定大倍率，再用全距的分离磁矩，最后送远。误差由[磁荷 (2)][charge]控制：近处三点先各向固定小比例的互离壳投影，再用局部读数的一次范数上盖，恰付 $C g_{L_{j+1}}^3$，常数可依该组极限距离。于是被积核逐点收敛。事件 $E_*$ 内至少一对相距固定正比例，故上述最小值上盖给统一可积控制。得到 (2)。正下盖可直接用[两团损失 (1)][loss]合并任意头两份，再用其余份的次可加性，取正小源的三次系数。两份均有 $q_j'(0)=1$，首项损失至少 $c_m N_j^3g_{L_{j+1}}^2$，除以 $mN_j a_j^2$ 仍有正常下界。

## 正场的粗控制

对所有 $u\in(0,\infty]$，有
$$
  \boxed{\begin{aligned}
         q_n(u)^{-2}&\asymp (\tanh u)^{-2}+H_n,\\
         \sup_{0<u\le\infty}a_n q_n(u)&\longrightarrow0 .
       \end{aligned}}                                                 \tag{3}
$$
第一行也可直接按[三次能量容量 (1)][energy]读出。这里给出后文需要的递推版本。令 $r_j=\lceil K m L_j\rceil$，$K$ 为固定充分大常数，$\Sigma_j$ 为半宽 $r_j$ 的立方边界。先取 $K$，后取 $m$ 使各子盒互离且全在父盒内部。以 $\Pi_j$ 记零场条件到 $\Sigma_j$。写
$$
      W_j(z)=\Pi_j(e^{zS_j}/Z_j(z))=1+U_j(z)+V_j(z),
$$
$U_j$ 为翻号奇部，$V_j$ 偶且居中。$q_j=\ell(U_j)/N_j$。对正源由[正源外盒 (3)][loss]，
$$
           \|U_j\|_\infty\le C_m a_j q_j,\qquad
           \|V_j\|_\infty\le C_m(a_j q_j)^2.                        \tag{4}
$$
第二式先有一次范数界，再多留固定倍率外层并用[偶混合 (1)–(2)][even]得到上确界。该稿为有界读数时按齐次性可用任意有界倍数。$a_j q_j\le C_m$ 是直接的盒磁荷上盖。

按子盒的平移记 $W_j^{(l)}$。最近邻条件独立给精确式
$$
       W_{j+1}=\frac{\Pi_{j+1}\prod_{l<m}W_j^{(l)}}
                              {E\prod_{l<m}W_j^{(l)}} .             \tag{5}
$$
子盒边界将各自内部和其余标记分开。分母在正源时至少为一，由 GKS 或 FKG；硬钉也可直接取极限。由单调性和[损失 (1)][loss]，
$$
      q_j/m\le q_{j+1}\le q_j,\qquad
          c_m(a_j q_j)^2\le 1-q_{j+1}/q_j\le C_m(a_j q_j)^2 .
$$
上盖用 (5)，分母偏离一为二次量级，奇部分子扣去单份和的次数至少三，$|\ell(F)|/N_{j+1}\le C_m\|F\|_\infty/a_{j+1}$，且相邻 $a$ 比有正常上下界。故相邻倒平方差与 $a_j^2$ 可比，由 $q_0=\tanh u$ 得 (3) 首式。任取固定 $k$，$H_n$ 末 $k$ 项除以 $a_n^2$ 趋于 $k$，故 $a_n^2/H_n\to0$，得到次式。

下一步在[边界消息](branch.md)中将 (3) 的常数倍比较改成有极限的首系数。

[full]: ../../20261214-absolute-magnetization/work/result.md
[odd]: ../../20261211-scale-rigidity/response/addition.md
[loss]: ../../20261211-scale-rigidity/capacity/loss.md
[energy]: ../../20261211-scale-rigidity/capacity/energy.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[even]: ../../20261211-tangent-uniqueness/thermal/rank.md
