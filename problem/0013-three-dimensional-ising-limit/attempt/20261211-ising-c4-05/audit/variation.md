# 正壁容量对有号高度的二阶展开

**ising-c4-05，条件证明。** 用[高度容量](../height.md)、[正背景双差分 (4)](../hull.md)、[两洞反向投影及核 (1)–(5)](../obstacle/pair.md)、[薄洞标定与容量极限](mouth.md)及其前提。固定任一实际磁切线 $X$，不要求尺度律。高度和水平都以同一格距缩放，先取磁切线极限，再作小振幅展开。本文的 $c_0=c_{\rm pl}$。

## 结论

$f$ 为实值紧支 Lipschitz 函数，$f_R(i)=\lfloor R f(i/R)\rfloor$。对 $v\in\mathbb R^2\setminus\{0\}$ 及趋近 $v$ 的 $i_R/R$，有极限
$$
   F_X(f)=\lim_R R^{-3} C(f_R;0),\qquad
   j_X(v)=\lim_R R^3 J(i_R)\asymp |v|^{-3}.                          \tag{1}
$$
$C(\cdot;0)$ 是有号高度相对于零高度的容量，$J$ 是[两洞稿](../obstacle/pair.md)的平壁三点核。$F_X(f)=c_X(f)$ 于 $f\ge0$，$F_X(-f)=-b_X(f)$ 于 $f\ge0$。存在 $\eta>0$ 使
$$
 \boxed{\quad
   F_X(\delta f)= c_0\delta\int f(x)\,d^2x+
      \frac{c_0^2\delta^2}{4}
       \iint (f(x)-f(y))^2 j_X(x-y)\,d^2x\,d^2y
         +O(\delta^{2+\eta}) .
 \quad}                                                              \tag{2}
$$
$\delta\downarrow0$，常数对所有实际切线及共同有界支撑、上确界和 Lipschitz 常数的 $f$ 一致。右侧积分绝对收敛。极限核为偶函数，在离零紧集上一致 Hölder。若另有尺度律，由[洞底稿 (2)](mouth.md)的旋转及伸缩协变，$j_X(v)=A_X|v|_2^{-3}$，$A_X>0$。这里没有选定 $A_X$。

第一极限由[洞底稿 (1)–(2)](mouth.md)同一证明。更具体地，把两个高度同升 $tR$ 格至非负，两者都在半宽 $LR$ 外截去共同的高台，过渡带可作 Lipschitz 截断。原来的相对容量与两个紧支正柱容量之差，在 $R^{-3}$ 单位下相差 $O_f(1/L)$，按该稿 (1) 以共同较小一方为基底，将两边的正增量分别估计。先送 $R\to\infty$，再送 $L\to\infty$。这也容许同一有界支撑内一致趋近的高度离散。对第二极限，在 $0,v$ 处各放一枚非零 Lipschitz 浅洞，半宽 $\epsilon\ll|v|$。按[两洞 (1)](../obstacle/pair.md)用两洞与两个单洞的 $b_X$ 之差除以两个单洞的 $b_X$ 之积，得到所求核的相对 $O((\epsilon/|v|)^\gamma)$ 近似。两单值由[内接盒 (1)](../cavity.md)严格下盖。送 $\epsilon\to0$ 得唯一性。该稿 (5) 给 Hölder 界，亦给离零紧集上的一致收敛。需要时缩小 $\gamma$ 至 $(0,1]$。

## 有号扫层恒等式

先在格上取整数 $m\ge0$ 及有界非负整数深度 $(a_i)$，在有限集外 $a_i=m$。以 $P_i$ 表平移不变字典序下在 $i$ 之前的全部第一层站。若 $j\le a_i$，令
$$
        A_j=\{(k,z):1\le z\le(j-a_k)_+\},\qquad
        E_{i,j}=c_0-d_{u_i}(P_i\cup A_j),\qquad u_i=(i,1).
$$
$d$ 为[高度稿](../height.md)的正钉增量。次模给 $0\le E_{i,j}\le c_0$。有
$$
 \boxed{\quad C(m-a;0)-c_0\sum_i(m-a_i)
           =\sum_{j\ge1}\sum_{i:\,a_i\ge j} E_{i,j} .\quad}          \tag{3}
$$
将两张高度从 $m-a,0$ 同时填到常数 $m$。在 $j$ 从大到小的步骤，把 $m-(a\wedge j)$ 换成 $m-(a\wedge(j-1))$，另表取 $a\equiv m$。当步以 $m-j$ 为基面，活动点按字典序升一格。在 $i$ 轮到时原来非活动的列已在第一层及以上钉正，故先前站和已有柱的并恰为 $P_i\cup A_j$。常数表每个活动点付 $c_0$。两次填充的总增量相减即得 (3)。

若活动集余有限，先只在大方片内做这一步。两表之间的相对容量在穷尽时按[高度 (1)–(3)](../height.md)收敛，因为两表不同的位置固定有限。取方片包含两表原先不同的所有位置。远处同一活跃点的两步费用差由有限厚度混差上盖为常数乘横向距离的负三次，求和可交换。若活动集有限，无需这一步。这样 (3) 没有相减无限面积。

## 两个局部估计

下述水平格上用最大范数。边长 $N$ 的正方片 $D$、高度 $1\le k\le N$ 有
$$
     0\le C(k\mathbf1_D)-c_0kN^2
                   \le C kN^2(k/N)^{1/4}.                           \tag{4}
$$
下盖由 (3)。取大方片 $D'$，由 $n\times n$ 枚边长 $N$ 的片铺成，$D$ 取中间一枚，$n$ 为充分大的奇数。用[洞底稿 (1)](mouth.md)第一行，以上界 $B(k\mathbf1_{D'})\le c_0k|D'|$ 及其余 $n^2-1$ 枚片的负洞容量之和下盖 $B(k\mathbf1_{D'\setminus D})$。由同稿 (7a)，相对损失至多
$$
       C\left[n^{-1}+n^2(k/N)(1+\log(N/k))\right].
$$
取 $n\asymp (N/k)^{1/4}$ 得 (4)。这一步只用完整常高方片，无须对尖角上的单站给额外上盖。

第二项估计用于有远距多组正钉的平壁。固定宏观参数 $H\ge1$，$0<g\ll l\ll r_0\le1$。以 $u_i$ 为心，在半径 $HR$ 内放入互距至少 $gR$、各距 $u_i$ 至少 $r_0R$ 的有限枚贴壁小柱片 $A_\nu$。第 $\nu$ 片在距 $u_i$ 为 $d_\nu$ 的水平位置 $y_\nu$ 附近半宽 $lR$ 的半盒内，含高度在内。各片是边长 $\asymp lR$、常高 $k_\nu\le c_* gR$ 的方柱，$c_*$ 充分小。令 $C_\nu=C(A_\nu)$，$A=\bigcup A_\nu$，$\mu=\sum C_\nu/(gR)^3$。当 $\mu$ 足够小时，
$$
 \begin{aligned}
 c_0-d_{u_i}(P_i\cup A)
     &=c_0\sum_\nu C_\nu J(y_\nu-i)\\
     &\quad+O\left((l/r_0)^\gamma \sum_\nu C_\nu d_\nu^{-3}
                           +(H/g)^3\mu^2\right)+o_R(1).             \tag{5}
 \end{aligned}
$$
这里 $o_R(1)$ 只在宏观参数固定后使用。$y_\nu$ 为格坐标。误差主项中的常数不依赖片数和这些宏观参数。

先截断 $P_i$ 至固定半宽 $K$ 的 $S$。回补代价至多 $C/K$，由[柱并 (4)](../hull.md)对第一层各远站逐个应用，背景 $A$ 任意。对每片的均值一硬钉权及 $S$ 的均值一硬钉权，在各自支撑留有 $gR/8$ 缓冲的互不交侧顶壁上作条件预测。可在所有期望及 $\chi$ 配对中使用预测的乘积，因远点在盒外。记第 $\nu$ 个预测为 $1+V_\nu$。此处每片可能比 $gR$ 宽，故对柱片用其**水平支撑外扩** $gR/8$ 的侧顶壁，顶部取在柱顶再高 $gR/8$ 处。

将第 $\nu$ 片切成 $O((lR/k_\nu)^2)$ 枚水平边长至多 $k_\nu$ 的小格胞。对整片事件给出外扩侧顶壁，依次条件化各小格胞的正钉事件。每步用[全记录 (2)](../oscillation.md)在[任意位置额外正钉下的版本](../hull.md)，条件概率的对数振幅至多 $C(k_\nu/(gR))^3$，因为先前格胞只相当于额外正钉。要点是小格胞的**水平尺度也取到柱高**，因此不需要对固定大水平尺度上的异号强制使用正柱容量。相加并用 (4) 的下界得 $\|V_\nu\|_\infty\le C C_\nu/(gR)^3$，这里用了 $\mu$ 小。空片略去。$S$ 与 $S\cup\{u_i\}$ 的预测分别为
$$
          1+C(S)P+o_K(R^{-3}),\qquad
          1+C(S\cup\{u_i\})P+o_K(R^{-3}),
$$
其中 $P$ 是 $S_i=\sigma_{u_i}-E_+\sigma_{u_i}$ 在自身半盒壁的预测，$\|P\|_\infty\le C(gR)^{-3}$。这次取 $K$ 固定，$R\to\infty$，用[反向投影 (3)](../obstacle/pair.md)。误差可以依赖 $K,g$，送极限后才取 $K$ 大。

写 $U=\prod_\nu(1+V_\nu)$。对上述两份近端权分别配对 $\chi$，再除以各自的乘积均值，取差得到
$$
 d_{u_i}(S\cup A)
 =d_{u_i}(S)
   \frac{\chi(PU)-C(A)E_+(P U)}{E_+U}+o_K(1).
$$
由 $|\chi(Z)|\le C(HR)^3 E_+|Z|$、$C(A)\le\sum C_\nu$ 和 $E_+P=0$ 可直接展开两个分式。虽 $C(S)$ 可以随 $K$ 增长，差式只保留 $d_{u_i}(S)$。又 $E_+V_\nu=0$，故 $E_+U=1+O(\mu^2)$，$\|U-1-\sum V_\nu\|_\infty\le C\mu^2$。主项 $\chi(P)=1$。线性项 $\chi(PV_\nu)$ 可先撤去两端预测，再用尺度 $d_\nu/8$ 的预测及[两洞稿 (4)](../obstacle/pair.md)，得
$$
       \chi(PV_\nu)=-C_\nu J(y_\nu-i)
           +O\big(C_\nu d_\nu^{-3}(l/r_0)^\gamma\big).
$$
其余各项总费用至多 $C(H/g)^3\mu^2$。先送 $R\to\infty$，再送 $K\to\infty$ 得 (5)。

## 逐点的损失

设 $f$ 的支撑在一个固定方片，$M>1+\|f\|_\infty$ 固定，$a(x)=M-f(x)$。在 (3) 取
$$
      m=\lfloor R\delta M\rfloor,\qquad
      a_i=m-\lfloor R\delta f(i/R)\rfloor.
$$
点 $i$ 附近的水平坐标为 $x=i/R$，深度坐标为 $t=j/(R\delta)$。只看 $0<t<a(x)$，记 $u=a(x)-t>0$。当 $i/R\to x$，$j/(R\delta)\to t$，$A_j$ 的高度在宏观上趋于 $\delta b_t$，其中
$$
                      b_t(y)=(t-a(y))_+ .
$$
它在 $x$ 的某半径 $c u$ 邻域内为零。对任意这样的趋近，先固定 $\delta$ 再取 $R$ 的上极限，
$$
       \limsup_R E_{i,j}\le C\delta(1+\log_+(1/u)) .                 \tag{6}
$$
若 $x$ 远离固定支撑方片，另有上盖 $C\delta (1+|x|)^{-3}$。事实上，宏观距离 $r\gtrsim u$ 的一个二幂档内，高度至多 $k=C\delta R\min(r,1)+O(1)$。将该档按边长至多 $k$ 的小方片分组，与单站用[柱并 (4)](../hull.md)，费用至多 $C k/(rR)$。各档相加给 (6)。远离支撑时 $a(x)=M$，$t\le M$，额外正钉只在固定支撑内，按同一组数估计即可。此远尾界可在所有 $R\delta\ge1$ 时统一使用，包括 $t=M$ 的粗取整。另有 $E_{i,j}\le c_0$，所以在固定 $\delta$ 后可用积分上下极限。对
$$
             T(x,t)=\int b_t(y) j_X(y-x)\,d^2y
$$
相同两套上盖去掉 $\delta$ 后成立，直接由核界可得。

## 网格估计与误差求和

取 $\lambda=1/512$，
$$
       H=\delta^{-\lambda},\qquad r_0=c\delta^\lambda,\qquad
       l=\delta^{12\lambda},\qquad g=\delta^{24\lambda}.
$$
先看 $|x|\le H,\ u\ge\delta^\lambda$，$c$ 取到使 $b_t$ 的支撑离 $x$ 至少 $4r_0$。截到 $|y|\le 3H$。当 $x$ 仍在固定支撑的两倍邻域内时，远尾损失至多 $C\delta/H$。其它 $x$ 无此项。切成网距 $l$ 的水平网格，边界可取到完整网格外缘。每格内缩使片间隙为 $g$。对保留小方片，用 $b_t$ 在该格的上下确界形成两组常高柱，格取整可再向外或向内多取固定格数。由次模，$E_{i,j}$ 随 $A_j$ 增大。因此用 (5) 分别做两组并夹住即可。若使用趋近列，格高度取该格的实际最大最小值，除以 $R$ 后与上述两界误差至多 $O(\delta l)+o_R(1)$。

删去间隙只损失
$$
                  C\delta H^2(g/l)r_0^{-3}+o_R(1).
$$
按宽度 $C\delta R$ 的小格胞分组，所覆盖的宏观总面积至多 $C H^2 g/l$，因为 $\delta\ll g$。同样适用于积分 $\delta T$。由 (4)，对于边长 $\asymp l$ 的保留片 $Q$，常高 $\delta b R+O(1)$，
$$
       R^{-3} C_Q
          =c_0\delta b\, |Q|
             [1+O((\delta/l)^{1/4})]+o_R(1) .
$$
这里 $|Q|$ 为宏观面积，$0\le b\le C$，若 $b$ 趋零直接用上界。因而 $\mu\le C\delta H^2/g^3+o_R(1)$ 一致小。以 $J$ 换成极限核，在每片把中心换成片内积分点的相对误差 $O((l/r_0)^\gamma)$。把该格 $b$ 换回 $b_t(y)$ 的绝对误差至多 $Cl$。从而
$$
 \begin{aligned}
 \limsup_R |E_{i,j}-c_0^2\delta T(x,t)|
   \ \le{}& C\delta\mathbf1_{\{|x|\le C_f\}}/H\\
    &+C\delta H^2(g/l+l)r_0^{-3}
         +C\delta^2 H^7 g^{-9}\\
    &+C\delta T(x,t)\big[(\delta/l)^{1/4}+(l/r_0)^\gamma\big].
 \end{aligned}                                                       \tag{7}
$$
这里 (5) 只需把其中的 $H$ 放大固定倍，$l$ 也可放大固定倍。上式误差对每个固定 $\delta$ 在格极限后使用。

将 (7) 按 $x,t$ 积分。第二行费用除以 $\delta$ 后至多
$$
      C H^4(g/l+l)r_0^{-3}+C\delta H^9 g^{-9}
                  \le C(\delta^{5\lambda}+\delta^{1-225\lambda}) .
$$
第三行使用 $T$ 的可积上盖。漏去 $|x|>H$ 的积分由远尾上盖至多 $C\delta/H$。漏去 $u<\delta^\lambda$ 的部分，固定支撑的两倍邻域内用 (6)，外部用远尾上盖，积分至多 $C\delta^{1+\lambda}(1+|\log\delta|)$。格上的积分以 $i/R$、$j/(R\delta)$ 标记的阶梯函数理解，固定 $\delta$ 时在有界区用 $c_0$ 支配，远处有统一可积上盖。故 (3) 除以 $R^3$ 再送极限，右边为
$$
       c_0^2\delta^2\int d^2x \int_0^{a(x)}T(x,t)\,dt
                            +O(\delta^{2+\eta})
$$
可取任意 $0<\eta<\min(\lambda,11\lambda\gamma)$。最后用
$\int_0^{a(x)}(t-a(y))_+\,dt=(a(x)-a(y))_+^2/2$
及核的偶性，得到 (2)。
