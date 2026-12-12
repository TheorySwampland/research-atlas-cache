# 硬线段两端的二次幂及概率中的对数项

采用[连通正钉集的加厚误差](saturation.md)、[整份外部记录](hausdorff.md)、[连续相同截面](strip.md)、[磁荷外壳导数](derivative.md)、[有背景的混差](curvature.md)及其候选前提。原格取轴向线段 $I_n=\{e_1,\ldots,n e_1\}$，令
$$
 a_n=L(I_n),\qquad p_n=\Pr(+I_n),\qquad f_n=\log p_n .
$$
$u=0,v=(n+1)e_1$ 是两端尚未钉的站。用 $m_n$ 表在 $+I_n$ 下的端点 $u$ 自旋均值。该处 $m_n=m_v$ 由反射对称性。$\Delta$ 在本页只记向前差。

## 端点和曲率

有原格双侧界
$$
 \boxed{\begin{aligned}
    a_n&\asymp g_n^{-1},&
    \Delta a_n&\asymp(n g_n)^{-1},&
        -\Delta^2a_n&\asymp(n^2g_n)^{-1},\\
    \Gamma_{+I_n}(u,v)&\asymp n^{-2},&
    \Delta^2 f_n&\asymp n^{-2}.&&
 \end{aligned}}                                                     \tag{1}
$$
余下各固定 $k\ge2$ 也有 $|\Delta^k f_n|\le C_k n^{-k}$。对数项的自然量级为
$$
         -\log p_n=\tau n+\Theta(\log n),\qquad
                 0<\tau=\lim_{n\to\infty}-\Delta f_n<\infty .      \tag{2}
$$
此处的 $\Theta$ 是上下常数倍，未主张对数项有唯一渐近系数。

沿任一取到磁切线 $Z$ 的格宽列 $R$，记 $a_Z(t)=C_Z([0,t]e_1)$。存在由 $Z$ 唯一确定、与其磁单位无关的正实解析函数 $k_Z(t)$，使 $n/R\to t>0$ 时有
$$
 \boxed{\begin{aligned}
   R^j\Delta^j a_n/u_R&\longrightarrow a_Z^{(j)}(t)
                   &&(j\ge0),\\
   R^{2+j}\Delta^{2+j} f_n&\longrightarrow k_Z^{(j)}(t)
                   &&(j\ge0),\\
       k_Z(t)&\asymp t^{-2}. &&
 \end{aligned}}                                                     \tag{3}
$$
$u_R\asymp1/g_R$ 为所选磁单位。$a_Z$ 在正半轴实解析，且
$$
        c\le t a'_Z(t)/a_Z(t)\le1-c,\qquad
                         -a_Z''(t)\asymp a_Z(t)/t^2 .              \tag{4}
$$
(3) 中只需硬线外律，无须线性磁场在一条线上有有限方差。

## 磁荷

首个量级见[连通硬钉 (4) 的线状采样](hausdorff.md)。次模性与平移给 $a_n$ 递增、离散凹。向前取足够大的固定倍 $M n$，由滑动幂有 $a_{M n}\ge2a_n$，以长割线和 $a_0=0$ 夹逼 $\Delta a_n$ 得 (1) 第二项。[重复截面 (1)](strip.md)用单个正钉作截面、两端空指定，不要求截面有正物理宽度。因此 $|\Delta^j a_n|\le C_j n^{-j}/g_n$，格点极限由[连通硬钉 (3)](hausdorff.md)识别。全纯正规族加上任意多项式逼近精度给 (3) 第一行。对 $+I_n$ 分别加 $u,v$，用[有背景混差 (5)](curvature.md)即得 $-\Delta^2a_n$ 的下盖。最后由 (1) 传到任一固定 $t$，$a_Z(t)-t a'_Z(t)=\int_0^t(a'_Z(s)-a'_Z(t))\,ds$，只在 $t/4\le s\le t/2$ 用二阶下盖，即得 (4) 的严格上界。

## 端点协方差

在 $+I_n$ 下把 $u$ 站再钉正，远端磁荷增加 $b_u/(1+m_n)$，其中 $b_u=\lim_{|y|\to\infty}\Gamma_{+I_n}(u,y)/G(0,y)$。故 $b_u=b_v\asymp1/(n g_n)$。取外部干净盒中心 $x=Kn e_1$，由[外壳稿 (1)](derivative.md)，
$$
      \Gamma_{+I_n}(u,x)\asymp \Gamma_{+I_n}(v,x)\asymp g_n/n.
$$
适当扩大包含两端的近盒即可。于 $x$ 的干净盒引用[中转 (1)](../../../20261211-ising-c4-05/relay.md)，得 $\Gamma_{+I_n}(u,v)\gtrsim n^{-2}$。另一方面有精确式
$$
     \Delta^2 f_n
       =\log\frac{p_n p_{n+2}}{p_{n+1}^2}
       =\log\left(1+\frac{\Gamma_{+I_n}(u,v)}{(1+m_n)^2}\right).   \tag{5}
$$
由[竖条内的仿射校正](strip.md)，在任一固定正紧区间的复邻域中，$p_n$ 有全纯插值，扣除对数中的仿射项后非零，模有一致正上下界。故对数二阶及更高阶导数一致有界，可对 $p'/p$ 使用 Cauchy 估计。于是 (5) 的右端至多 $C n^{-2}$，同理有各阶上盖。有限个起始长度的严格正性也可由绕开线段的有限通路和正键给出。有限能使 $p_{n+1}/p_n$ 一致离零和一，$\Delta^2 f_n>0$ 给出 $\tau$。由 $\Delta^2 f_n\asymp n^{-2}$ 作两次求和即得 (2)。

## 消掉相邻截面的局部概率

为证明 (3) 第二行，仅有对数高阶界尚缺唯一性。取物理长度 $t,s,r>0$，格上核心正线段 $A$ 长 $n$，在其左、右分别接长为 $h,k$ 的两段 $P,Q$，其中 $n/R\to t,h/R\to s,k/R\to r$。有
$$
      f_{n+h+k}-f_{n+h}-f_{n+k}+f_n
              =\log\frac{\Pr(+P,+Q\mid +A)}
                               {\Pr(+P\mid +A)\Pr(+Q\mid +A)} .     \tag{6}
$$
先在紧靠 $A$ 的两头各删 $\lfloor\eta R\rfloor$ 站，$0<\eta<\min(s,r)/4$。右侧的误差至多 $C_{t,s,r}\eta^a$，$a>1/2$ 为滑动幂下端。确实依次删两端，混差的改变量由 GHS 上盖于无背景时删去的短段与整个对端的混合对数配分。短段到对端距离 $\gtrsim tR$，由[近远交叉比 (3) 的小端推论](../../box/posterior.md)及滑动幂即得该上盖。

固定 $\eta$ 后三枚线段有正物理间距。联合全正概率除以各自边际概率的乘积，以及任意两份这样的比值，沿指定磁切线均有唯一的正极限。为此，将各段改为固定小物理厚度 $\delta\ll\eta$ 的长方盒，逐份由[远侧全记录 (1)](hausdorff.md)比较。更换一份时只读其余各份的全正事件，其条件概率与零场概率之比的对数误差为 $O_\eta(\delta^\epsilon)$，与这些事件本身的稀有程度无关。固定 $\delta$ 的长方盒比由[硬盒外律 (7)](../../box/fixed.md)取得。对三端情形，逐端更换成有限软场后相对配分比由磁场联合律确定，再令强度趋于无穷。双向正界来自分块相对混合。于是删短段后 (6) 的极限唯一，送 $\eta\downarrow0$ 得原式亦然。

任取对数插值二阶导数的一条局部全纯子极限 $k$。由 (6)，
$$
                \int_0^s\int_0^r k(t+x+y)\,dy\,dx
$$
在所有子列上相同。送 $s,r\downarrow0$ 即得 $k$ 唯一。全纯正常收敛后，各固定阶网点差分给 (3) 第二行，由 (1) 得第三行。$m_n$ 另有极限 $m_*=2e^{-\tau}-1$，故 $R^2\Gamma_{+I_n}(u,v)\to(1+m_*)^2 k_Z(t)$。

## 有尺度律时

不论是否有尺度律，若 $Z'$ 与 $Z(\lambda\,\cdot)$ 只差磁单位，则 $k_{Z'}(t)=\lambda^2 k_Z(\lambda t)$。这是 (3) 沿同一列改用 $\lambda R$ 作长度单位。若 $Z$ 自身有尺度律，则 $k_Z(t)=\alpha_Z t^{-2}$，$\alpha_Z>0$。若所有切线的该常数共用同一值 $\alpha$ 且均有尺度律，则 (2) 加强为
$$
                 -\log p_n=\tau n+\alpha\log n+o(\log n).
$$
这里的假设未证。即使单独取得这一对数系数，也没有从它推出全律唯一性。
