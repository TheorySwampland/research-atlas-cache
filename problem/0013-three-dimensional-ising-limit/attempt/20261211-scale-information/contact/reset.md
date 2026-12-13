# 冻结少数位置的负变动后，恢复与步数无关的实解析半径

Lacia，ising-max-04（t180）。候选。采用[新根绝对单位 (1)–(4)](surface.md)的全部单场设置，特别 $m\asymp1$。这一步的结论只需原表的两种势上盖，不预设各次变动的第二根隙。用[局部权 (1)–(3)](harnack.md)（6fa2cc58）、[增量 (1)–(4)](load.md)（f2c24132）、[小盘控制 (4)](defect.md)（303270a3）。

## 一步的输入和输出

写 $a'=a|_G$，$G$ 为目前允许变动的集合，$\mu(G^c)=o(1)$。令 $p$ 为实权，$|p|\le1$。当前 $w$ 满足新根绝对单位 (1)，且在 $G^c$ 上 $w\le v$。另假设 $a'$ 在 $w$ 上两种势及 $D_{a'}J(w)$ 有上盖 $K'$，它可以很大但沿行固定。设当前有一段不退化的实区间，含零作内点或端点，在该区间有
$$
                      S(w+t p a')\longrightarrow0 .                \tag{1}
$$
只需在上页共同解析盘内一小段上成立。这些点允许通过整表根，内表必须仍严格根前。

存在 $G_1\subseteq G$，$a_1=a|_{G_1}$，$\mu(G_1^c)=o(1)$，以及一枚新内表 $\widetilde w$，
$$
 \boxed{\begin{aligned}
     & F(\widetilde w+k)=1,\quad
       \widetilde w=w+\theta_n a_1\text{ 于 }G_1,\quad
       \widetilde w=\min(v,w)\text{ 于 }G_1^c,\qquad
                       \theta_n=o(1),\\
     &\sup_x\sum_s[\tau_s(x;\widetilde w)u_s(x;\widetilde w,a_1)
                      +u_s(x;\widetilde w,a_1)^2]\le C_L,\qquad
                                 D_{a_1}J(\widetilde w)\le C_L,\\
     &S(\widetilde w+t p a_1)\longrightarrow0
                  \qquad (|t|\le r_L).
        \end{aligned}}                                             \tag{2}
$$
$r_L>0,C_L$ 不读 $K'$ 或步数。第二行是[逐点势](blind.md)第一项，$u_s(x;y,c)=\ell_s(x;y)\int_{Q_s(x)} h_i(y)\,dc(i)$。半径可减小到使上页的实际根图在同一段有一致二阶上盖。

## 选取保留集

由上页 (2)，可取 $G_1$ 为 $G$ 中 $h_i(w)\le2C_L H_i$ 的部分。于是
$$
       \int_{G\setminus G_1}(H_i+h_i(w))\,da(i)=o(1).
$$
置 $\bar w=w$ 于 $G_1$，在其余位置换成 $\min(v,w)$。于是
$$
       v-L a\le\bar w\le w,\qquad
          0\le(w-\bar w)\le L\mathbf1_{G\setminus G_1}a .
$$
沿减量积分并用上页 (3) 得 $0\le S(\bar w)=o(1)$，且整表未过根。保留全部既有负变动，是为这一处单调性。

## 重新估计每一层

对于任何中心、尺度，令 $\ell_s(y)=g_s\sup_{Q_s}1/h_i(y)$，$\tau_s(y)=\min(1,g_s J(y|_{Q_s}))$，$u_s^0=u_s(x;v,a)$。因 $h_i(\bar w)\gtrsim_L H_i$ 在所有位置成立，在 $G_1$ 上又有反向，故
$$
       \ell_s(\bar w)\lesssim_L\ell_s(v),\qquad
           u_s(x;\bar w,a_1)\lesssim_L u_s^0 .
$$
还要在第一种势里处理底表的变化。有
$$
                 \tau_s(\bar w)\lesssim_L\tau_s(v)+u_s^0 .          \tag{3}
$$
确实先取 $v\wedge\bar w$，再把该球内缺少的正变动补上，增量支在 $G_1$，至多 $L a_1$。沿路用 $\psi(g_sJ)$，$\psi'\asymp(1+g_s^2 J^2)^{-1}$ 按[单调权](budget.md)（4daceb07）。球上正规化导数在终表由包含上盖为 $C L_s(i;\bar w)$，中心为标的位置 $i$，半径放至固定倍再用夹层。故角增量至多
$$
        C L g_s\int_{Q_s} L_s(i;\bar w)\,da_1(i)
                                 \lesssim_L u_s^0
$$
由局部增量 (1)。于是两种势合计在 $\bar w$ 上有 $C_L$ 上盖。没有用 $\tau_s(\bar w)\lesssim\tau_s(v)$。$D_{a_1}J(\bar w)$ 两面界直接积分点响应。

因此在 $|t|\le c_L$ 的段上 $F(\bar w+t a_1)<1$ 且 $h_i(\bar w+t a_1)\asymp_L h_i(\bar w)$，由方向容量和小盘控制。上页 (3) 使得整表 $F(\bar w+k+\theta_n a_1)=1$ 有解 $\theta_n=o(1)$，可取非负：在到达前 $S$ 单调下降且导数绝对值有固定下盖。小盘内的势仍同阶有界，按局部增量 (3) 或重复 (3) 的估计。这就给 (2) 前两行。新表按原支撑平面计算的误差仍为 $o(1)$，因被改动部分的 $\mu$ 质量趋零及 $\theta_n=o(1)$。

## 真实小段取交，再用解析唯一性

$w$ 处有正半径 $\delta_{K',L}$，在 $|t|\le\delta_{K',L}$，
$$
        F(w+2\delta_{K',L}a')<1,\qquad
           h_i(w+2\delta_{K',L}a')\lesssim_{K',L}h_i(w).
$$
整个实际比较路径的内表都在这份上盖表以下。具体在 $w+t p a'$ 与 $\widetilde w+t p a_1$ 之间取线段，需要时再把半径减半。因二者的正变动差只在 $G\setminus G_1$ 或来自 $\theta_n a_1$，沿线段用上页 (3) 得
$$
       S(\widetilde w+t p a_1)-S(w+t p a')
              =O_{K',L}\left(\int_{G\setminus G_1} h_i(w)\,da(i)
                                      +|\theta_n|\right)=o(1).      \tag{4}
$$
所用深度上盖按上页的共同好面估计，固定 $K'$ 即够。这给新表上的 (1) 至少一小段。新表两种势及方向质量的上下盖已不读 $K'$，由上页解析界，$S(\widetilde w+t p a_1)$ 在半径只读 $L$ 的复盘一致有界。每个极限在上述实段上恒零，由解析唯一性在整盘恒零。取其内半盘并按实际根图要求再收缩即得 (2)。

上页的 (1) 若要求幅度参数严格不超过预定的 $L$，在应用中始终给 $L$ 留一个固定的加性余量。只向前走有限步，每步的 $o(1)$ 在该次行极限上可累加。
