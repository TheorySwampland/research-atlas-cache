# 光滑变号磁源的首个非局域项集中在过零曲面

## 1　候选结论

采用[磁压差](magneticcost.md)、[梯度求和律 (1)–(3)](rampward.md)的候选输入。取光滑紧支实函数 $f$。在支撑内部零点集由一张紧致光滑曲面 $\Sigma$ 构成，允许多分支，$|\nabla f|>0$ 于 $\Sigma$。其余区域只须在去掉 $\Sigma$ 一个固定小管后满足
$$
              |\nabla f|\le C |f|^{1-\gamma},
              \qquad 0<2\gamma<1/(3-\alpha).
                                                                    \tag{1}
$$
例如可在光滑域边上用指数平坦截断。没有阶跃外缘。归一 $G_X(1)=1$，$D_X(h)=\int p_X(h)-P_X(h)$。令 $L\to\infty$，选 $\ell\to\infty$ 使 $\ell M_X(\ell)=L$，$Y=S_\ell X$。则
$$
 \boxed{\quad
       D_X(f(\cdot/L))=
       (L/\ell)^2
       \left\{\int_\Sigma \tau_Y(|\nabla f|)\,dA+o(1)\right\}.
       \quad}                                                       \tag{2}
$$
误差统一于实际切线。$\tau$ 由一次直接的偏置积分给出，严格正。注意 $S_\ell$ 变动，未假定它有极限。若有齐次律 $g_X(r)=r^{-\Delta}$，则
$$
   \frac{D_X(f(\cdot/L))}{L^3}
       = L^{-1-2/(4-\Delta)}
         \left\{\tau_X(1)\int_\Sigma|\nabla f|^{2/(4-\Delta)}\,dA+o(1)\right\}.
                                                                    \tag{3}
$$
这严格先于每体积的普通二阶梯度项。源取零时的正则性决定主项。对有效作用中指定磁化过零，最优源可平得多，不能据此推断相同次数。

## 2　有限高度看见的切平面

写 $N=L/\ell=M_X(\ell)$，换单位后左边恰为 $D_Y(h_N)$，$h_N(x)=N f(x/N)$。按[移动截顶 (4)](magneticcost.md)，
$$
  D_Y(h_N)=\sum_{\epsilon=\pm1}\int_0^\infty da
       \int_{\epsilon h_N(x)>a}
     [m_Y(a)-m_{Y,x}(\epsilon[h_N]_{-a}^a)]\,dx .                   \tag{4}
$$
$m_{Y,x}$ 是局部均值密度。连续版本由沿实现格积分得到，也可对 $a$ 用紧支场压力的链式法则，截顶在几乎处处的高度可微，支撑固定，磁化在有界底场下一致有界。括号非负。

先将 $a$ 限在 $0<d\le a\le D$，只看距 $N\Sigma$ 不超过 $K$ 的点。若 $Y_j\to Y_*$，正规坐标 $x=N s+z n_s$，$n_s$ 为正梯度方向，$|z|\le K$，则在 $x$ 周围任意固定球内，
$$
                   h_N(x+y)=|\nabla f(s)|(z+n_s\cdot y)+o(1).
$$
因而 (4) 在此管内除以 $N^2$ 后趋于
$$
 \int_\Sigma dA(s)\sum_{\epsilon=\pm1}\int_d^D da
     \int_{|z|\le K,\ \epsilon qz>a}
            [m_{Y_*}(a)-m_{\epsilon q n_s,\epsilon q z}^a]\,dz ,
                    \qquad q=|\nabla f(s)| .                       \tag{5}
$$
为使这一步只用窗收敛，可在积分中把 $x$ 改成 $x+u$，对 $u$ 取固定光滑紧支概率平均，全部选择条件也改用 $x+u$，基点 $z$ 的范围相应加宽。对每个基点这是紧支窗，窗边界极限为零测度，局部均值由 $m_{Y_j}(a)$ 上盖。先把底场截在大球，再用实倾斜收敛和[过零层第 4 节](rampgap.md)的尾界。局部极限中 $z$ 换为 $z+n_s\cdot u$，即 (5) 的弱锚点约定。Jacobian 除以 $N^2$ 后一致趋一。送 $K\to\infty$ 再送高度两端趋满，旋转和翻号后 $t=q|z|$ 给出 (2) 的系数。

## 3　逐档控制端部

写 $a$ 档为 $[a,2a]$，$r=r_{a,Y}$ 满足 $aM_Y(r)\asymp1$。对 $v=\epsilon h_N$ 取
$$
   w_{a}(x)=\min(1,(v(x)/a-1)_+).
$$
按磁压差稿 (5) 及第 4 节，在这档的贡献至多常数乘
$$
 r^{-3}\sum_{l=a,a/2}\ \sup_{|y|\le C r}
                   \int |w_l(x+y)-w_l(x)|^2dx .                    \tag{6}
$$
此处沿用用短步控制长位移的证明，可将指数尾的每一档分成若干短步。若限制积分基点的位置而保留长位移，用该稿 (5) 的原指数权即可。

在 $\Sigma$ 管内把每个符号的截顶函数分为两部分，先乘一份固定在 $x/N$ 变量上的光滑截断，等于一于小管、支于稍大正规管，其余乘补函数。第一部分满足
$$
        \|\nabla w_l^{(1)}\|_1\lesssim N^2,\qquad
        \|\nabla w_l^{(1)}\|_2^2\lesssim N^2/a ,
                                                                    \tag{7}
$$
因为高度在 $[l,2l]$ 的管区体积至多 $C a N^2$，斜率至多 $C/a$，截断导数另付 $C/N$，只需计 $a\lesssim N$。故 (6) 除以 $N^2$ 后这一部分至多 $C\min(r^{-2},1/(ar))$。两端二幂可和，$a$ 大端用 $1/(ar)\asymp r^2 g_Y(r)$。

在其余部分用 (1) 得 $\|\nabla w_l^{(2)}\|_2^2\lesssim N(N/a)^{2\gamma}$。故 (6) 归一后至多
$$
                    C N^{2\gamma-1} a^{-2\gamma}/r .
$$
对 $a\le1$，有 $1/r\lesssim a^{1/(3-\alpha)}$。对 $1<a\lesssim N$，有 $1/r\lesssim a^{1/(3-\beta)}$。求和为 $o(1)$，因为 $2\gamma<1/(3-\alpha)$ 且 $\beta<3/4$。这同时去掉外缘和定号的体区。若 $\ell$ 的选择不唯一，前面的换单位和估计对每个选择都成立。

最后验证紧高度档在正规管深处以外没有剩余质量。对 (6) 之前的指数权差平方，$|y|>K/2$ 的部分，用 (7) 和另一区的二次界给归一后 $C_{d,D}e^{-c_{d,D}K}$。对 $|y|\le K/2$，从距 $N\Sigma$ 大于 $K$ 的位置出发，连线仍距曲面至少 $K/2$。若 $K>C_f D$，在管区截顶函数沿线的导数只剩下截断导数，二次积分至多 $C N$。另一区仍为 $o(N^2)$。故可按第 2 节的顺序取极限。$\tau_Y$ 的连续性由[求和律 (6)](rampward.md)和局部收敛得到，紧性遂给统一误差。证毕。
