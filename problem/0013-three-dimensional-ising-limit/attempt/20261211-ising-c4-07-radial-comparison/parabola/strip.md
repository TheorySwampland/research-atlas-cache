# 两份光荷上端给出全谱反向波的常数一收缩

ising-max-07，Lacia。2026-12-12 UTC。固定题定三维单位键、最近邻、精确临界、零场、无限体积自由态的任一实际磁切线，取增广网。以下使用 t16x [楔半圈](../../20261211-ising-kac-fold/modular/wedge.md)（0400e745）、[全角真菱形图 (1)–(3)](../../20261211-ising-kac-fold/mellin/whole.md)（fc898ddb）、t16y [边界指标 (1)、(3)](../../20261211-scale-rigidity/sphere/indicator.md)（4da41b36）、12 [两方向上端 (2)](../../20261212-ising-12-scale-flow/cone/triangle.md)（667bbbeb）及各自所列候选输入。这里从两端指标转到**整份质量谱**，包含任意静止自旋和总角，常数不随这两者增长。没有要求两枚光荷可交换。

## 结论

在 $u=t-x,\ v_{\rm coord}=t+x,\ y$ 中用相位 $au+bv_{\rm coord}-ky$，$E=a+b,\ 4ab=k^2+M^2$。取右楔 $u<0<v_{\rm coord}$，模推进为 $U(x)=e^{ixK}$，满足
$$
      U(x)(a,b,k)U(-x)=(e^{-x}a,e^xb,k),\qquad S_W=Je^{-\pi K}.
$$
$J$ 是模共轭，保持 $a,b$，反转 $k$。去掉真空。给 $A=Q_+,B=Q_-$，取
$$
  v\in E_{A\le l^2}\mathcal H\cap E_{B\le m^2}\mathcal H,\qquad
  l,m\ge0,\qquad w=v^\natural .
$$
这已确保 $v\in\mathscr B$，$w$ 先只在有限能量带内读。记
$$
      F=2(m\sqrt b-l\sqrt a),\qquad G=2(m\sqrt b+l\sqrt a).
$$
则
$$
 \boxed{\begin{aligned}
      e^{iF}v&\in\operatorname{Dom} e^{-2\pi K},\\
      e^{-2\pi K} e^{iF}v&=e^{-iF}v,\qquad
      e^{-\pi K} e^{iF}v=e^{-G}Jw,\\
      \|e^{-G} w\|^2
        &=\langle v,e^{-2iF}v\rangle
          =\|v\|^2-\tfrac12\|(1-e^{-\pi K})e^{iF}v\|^2 .
 \end{aligned}}                                                     \tag{1}
$$
特别 $0<\|e^{-G}w\|<\|v\|$ 对每个非零输入成立。最后一个严格性只需去真空后推进没有不变向量，这由 $b>0$ 和推进伸缩即得。对两份输入 $v_1,v_2$ 各自取一对上端，则
$$
 \boxed{\begin{aligned}
   \langle v_1,e^{\pm i(F_1+F_2)}v_2\rangle
     &=\langle e^{-G_1}Jw_1,e^{-G_2}Jw_2\rangle,\\
   \langle v_1,\sin(F_1+F_2)v_2\rangle&=0 .
 \end{aligned}}                                                     \tag{2}
$$
两个号各自成立。右边可按共同 $a,b$ 谱积分，其中还允许横动量和质量的共同截断，详见末节。特别对同一 $v$，在整个 $l,m$ 上端允许的右上象限中，$\langle v,\cos(2F)v\rangle$ 是 $(l,m)$ 的完全单调函数。此处完全单调取开象限内任意次混合导数的交替符号。只用到两份真实低谱投影的交。

## 复推进的两个半圈

令 $P_N=\mathbf1_{\{N^{-1}\le a,b\le N\}}$。先固定 $N>1$。将证明 $P_N U(x)v$ 按 Hilbert 范数延拓成全纯的 $2\pi i$ 周期函数 $Z_N(z)$，且
$$
 \begin{aligned}
     Z_N(x+i\pi)&=P_N U(x)Jw ,\\
     \|Z_N(x+iy)\|&\le C_N e^{C_N e^{|x|/2}}\,\|v\|
                                 \qquad(0\le y\le 2\pi).
 \end{aligned}                                                       \tag{3}
$$
常数可依赖 $l,m$。只在 $P_N$ 后写第一行右端，$x$ 为实时它只用原 $w$ 的有限能带。这里给出一个小窗除法以避免假定无窗的推进解析性。

取实非负时间 Gevrey 概率窗 $\varphi$ 紧支于 $(-1,1)$，$\chi(s)=\int e^{ist}\varphi(t)\,dt$ 在实轴有 $|\chi|\le1$ 以及大端 $|\chi(s)|\le e^{-c|s|^\alpha}$，$1/2<\alpha<1$。对 $R\ge2$，取 $n=\lceil\sqrt R\rceil$，$\delta=\kappa/R$，记
$$
        T_\pm=\chi(\delta E)^n e^{\pm 2i n\delta(b-a)} .
$$
这是 $n$ 枚同窗的时间卷积，另作一次空间平移。未平移的窗支在 $(-n\delta,n\delta)$，故可取半径严格在 $n\delta$ 和 $2n\delta$ 之间的真菱形，平移后分别落在右、左楔。由全角图 (2)、平移协变及模图包含，
$$
           e^{\mp\pi K} T_\pm v=J T_\pm w.
$$
这里 $T_\pm$ 在两槽相同，因为原时空窗实。对右端有
$$
                \|T_\pm w\|\le C e^{C\sqrt R}\|v\| .               \tag{4}
$$
事实上由边界指标稿 (3)，$j\le E<j+1$ 的反向波范数至多 $C e^{C\sqrt{j+1}}\|v\|$。从 $j\ge C_\kappa R$ 起，窗的 $n$ 次幂另付 $\exp(-c_\kappa\sqrt R(j/R)^\alpha)$，取 $C_\kappa$ 充分大即可求和。小端的多项式因子吸收入 (4)。

在 $0\le\pm\Im z\le\pi$，$P_N e^{izK}T_\pm v$ 为连续到边界的全纯波，范数有 (4) 的上盖。在 $|\Re z|\le\log R$ 选 $\kappa>0$ 只依赖 $N,\varphi$ 且充分小，将 $T_\pm$ 中的 $(a,b)$ 换成 $(e^{-z}a,e^z b)$ 后在 $P_N$ 上可逆，逆范数至多 $e^{C_N\sqrt R}$。这是因为 $\delta(e^{-z}a+e^z b)$ 在 $\chi(0)=1$ 的一个小圆盘内。用这个逆乘上上述全纯波，所得实边恰为 $P_N U(x)v$。在 $x\pm i\pi$ 两个平移坐标同时变号，除去的乘子正好是 $J T_\pm J$ 经实推进后的值，故边值为 $P_N U(x)Jw$。在重叠矩形内由实边唯一性相合，沿各实边及上下两边相同的边值可用 Morera 粘接。对每个 $x$ 取 $R=2e^{|x|}$ 即得 (3)。

## 两端定型

先取 $l'>l,m'>m$，置
$$
      F'(z)=2(m'e^{z/2}\sqrt b-l'e^{-z/2}\sqrt a),\qquad
             Y_N(z)=e^{iF'(z)} Z_N(z).
$$
在 $0\le y\le 2\pi$，
$$
     |e^{iF'(x+iy)}|
        =\exp\{-2\sin(y/2)(m'e^{x/2}\sqrt b+l'e^{-x/2}\sqrt a)\}.
$$
故两外边的范数均不超过 $\|v\|$。在 $y=\pi$ 上范数有界。具体由 (3)，该范数等于
$$
   \left\|\mathbf1_{\{e^x a,\,e^{-x} b\in[N^{-1},N]\}}\,
           e^{-2(m'\sqrt b+l'\sqrt a)}w\right\| .
$$
当 $x\to+\infty$，此窗在 $a/E\to0$，$E$ 与 $e^x$ 可比的能带上。故由边界指标 (1)，给定 $m<m''<m'$，每个所用单位能带的模在高端至多 $\exp(2m''\sqrt E)$，这里可用带的下端代替 $E$。因 $\sqrt{b/E}\to1$，指数有严格余量。$x\to-\infty$ 时用 $b/E\to0$ 及 $l'>l$。有限 $x$ 段由 (3) 得界。

先在每个宽 $\pi$ 的半条带用 (3) 和三道边值取得内部有界。为说明指数阶数，设半带中线为 $y_0$，乘 $\exp[-\epsilon\cosh(\gamma(z-iy_0))]$，取 $1/2<\gamma<1$。在两竖端的一致衰减胜过 (3)，用最大模再去 $\epsilon$。此后在整个宽 $2\pi$ 的条带用两道**外**边值，因已有界，可改取 $0<\gamma<1/2$ 作同一论证。得到 $\|Y_N(z)\|\le\|v\|$。全程可先取任意单位标量槽。对每个固定 $N,z$ 降 $l',m'$ 至 $l,m$，仍有
$$
         \boxed{\quad
          \left\|e^{\,2i(m e^{z/2}\sqrt b-l e^{-z/2}\sqrt a)}
                               Z_N(z)\right\|\le\|v\| .
                  \quad}                                          \tag{5}
$$
这一步须先用指标的严格余量，不能在第一轮直接用临界增长。

## 解除紧带

(5) 的向量在各 $P_N$ 上相容，故升 $N$ 给宽 $2\pi$ 带上的有界全纯波，外边弱连续。弱连续性先在紧能量且 $a,b$ 离零的测试上成立，一致有界可扩到所有测试。下边是 $U(x)e^{iF}v$，上边是 $U(x)e^{-iF}v$。用 $K$ 紧谱投影对下边作解析延拓，边值唯一性给带内逐 $K$ 截断后的波，上边即 $e^{-2\pi K}$ 的逐段读数。解除 $K$ 截断给 (1) 首两行，中线用 (3)。余式由 $e^{-\pi K}$ 自伴及两端等范。对两份不同输入先移一个 $e^{-\pi K}$ 到任一侧得 (2)。

具体地，若 $C$ 是与 $U(x)$ 强对易的有界算子，便有
$$
     \langle e^{iF_1}v_1,C e^{-iF_2}v_2\rangle
       =\langle e^{-G_1}Jw_1,C e^{-G_2}Jw_2\rangle
       =\langle e^{-iF_1}v_1,C e^{iF_2}v_2\rangle .                 \tag{6}
$$
可取 $C$ 为质量、横动量和内部静止自旋的联合谱投影，这些量在所用推进下不变。若还与 $a,b$ 强对易，两端相位才可直接相加。本稿没有将 $C$ 作用后的波重新放入原来的光荷低谱交，也没有给出该低谱交的充分条件。
