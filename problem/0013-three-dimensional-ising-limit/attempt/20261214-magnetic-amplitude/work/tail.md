# 一盒临界磁化的稀有整数与相邻概率比

采用[两长度压强 (1)](bulk.md)、[全频率上盖 (3)](box-wave.md)和[局部定理 (1)–(2)](local.md)。令 $N=L^3,\ p_L(j)=\Pr_0(S_L=j)$。只考虑允许的正整数 $j\equiv N\bmod 2$，
$$
                  j/T_L\to\infty,\qquad j/N\to0.
$$
选唯一 $h>0$ 使 $\Psi_L'(h)=j$，$V=\Psi_L''(h)$。记
$$
          \delta=(3-\Delta)/\Delta=1/(\alpha-1),\qquad
            r=\min\{m\ge1:hT_m\ge1\},\qquad K=(L/r)^3 .
$$
则 $h\to0,\ r\to\infty,\ hT_r\to1,\ L/r\to\infty$。的确，全支撑保证解存在唯一，GKS 给 $j/N\ge\tanh h$。又零场二点上盖给 $j\le C h T_L^2$，故 $hT_L\to\infty$。严格滑动幂和相邻比趋一给出其余结论。由[压强 (4)](bulk.md)，
$$
       j/N\sim\alpha P g_r,\quad h j\sim\alpha P K,\quad
                          V\sim j/(\delta h).                       \tag{1}
$$

## 单点、尾部和超出量

有乘法等价
$$
  \boxed{\begin{aligned}
       p_L(j)&\sim\frac{2}{\sqrt{2\pi V}}
                                      e^{\Psi_L(h)-h j},\\
       \Pr_0(S_L\ge j)&\sim\frac{1}{h\sqrt{2\pi V}}
                                      e^{\Psi_L(h)-h j},\\
       -\log\Pr_0(S_L\ge j)&\sim h j/(\delta+1).
  \end{aligned}}                                                     \tag{2}
$$
最后一行未自动适用于 $p_L(j)$，因为允许 $K$ 比 $\log L$ 小。在尾事件下 $h(S_L-j)$ 收敛到均值一的指数律，并与[小区记录](local.md)在总变差下渐近独立，记录的边际可换成 $\mathbb P_h$ 下的边际。这里总变差比较的是**当下离散超出量分布**与记录的联合相对于边际之积，指数律部分用弱收敛。

证明。对 $m\ge0$ 将联合期望写成
$$
       e^{\Psi_L(h)-h j-2mh}\,
                      E_h[F\mathbf1_{S_L=j+2m}] .
$$
固定 $mh$ 在紧段时，$2m/\sqrt V=o(1)$，由局部定理得后者为 $(2/\sqrt{2\pi V})(E_h F+o(1))$，对所有允许的 $F$ 一致。全段用 $C/\sqrt V$ 上盖，故可按几何权求和得到 (2)。同一估计也允许对每一个 $m$ 各选一份 $F_m$，证明总变差结论，甚至可用参数 $1-e^{-2h}$ 的几何律代替当下 $m$ 边际。由 $\Psi_L(h)/(h j)\to1/\alpha$ 及 $h\sqrt V\asymp\sqrt K$ 得最后一行。

## 所有固定阶对数差

对每个固定整数 $k\ge1$，
$$
   \boxed{\displaystyle
         \frac{(j/2)^k}{h j}\Delta_2^k\log p_L(j)
                  \longrightarrow
              -\prod_{\ell=0}^{k-2}(\delta-\ell).}                 \tag{3}
$$
$k=1$ 时右边为负一。故在该区间内
$$
         \tfrac12\log[p_L(j)/p_L(j+2)]\sim h,\qquad
                         \Delta_2^2\log p_L(j)\sim-4/V .
$$
特别是严格对数凹，无须把有限体压强以主项替换到指数中。若 $\delta$ 恰为整数且高阶的右边为零，(3) 只给对应精度的小量。

## 让求和点连续移动

写 $y$ 取一附近的固定小闭段，令 $h_y$ 满足 $\Psi_L'(h_y)=j y$。由[复压强](bulk.md)和极限二阶导数有正常下界，
$$
      h_y/h\longrightarrow y^\delta,\qquad
      I(y):=(h_y j y-\Psi_L(h_y))/(h j)\longrightarrow
                                y^{\delta+1}/(\delta+1)
$$
均在每个固定 $C^k$ 范数下成立。因为可以对逆函数逐次求导，且 $I'=h_y/h$。设 $\lambda=T_r\sqrt K$。对实 $y$ 定义
$$
     D(y)=\frac{\lambda}{2\pi}\int_{-\pi/2}^{\pi/2}
                  E_{h_y}e^{i\theta(S_L-j y)}\,d\theta .
$$
当 $jy$ 是允许的整数时，
$$
         \log p_L(j y)=-h j I(y)+\log(2/\lambda)+\log D(y).         \tag{4}
$$
下面证明 $D(y)$ 在每个固定 $C^k$ 范数下趋于一个严格正函数。于是 (4) 右端给出一份合适的光滑插值。步长 $2/j$ 的第 $k$ 阶差乘 $(j/2)^k$ 相当于取 $k$ 阶导数在相应小立方上的平均。常数项消去，$\log D$ 仅付 $O_k(1)$，得 (3)。

在 $|\theta| T_r\le\epsilon$ 区域以 $t=\lambda\theta$ 换元。被积函数的连续对数为
$$
       \Psi_L(h_y+i\theta)-\Psi_L(h_y)-i\theta\Psi_L'(h_y).
$$
由复压强，每个固定阶关于 $y$ 的导数均为 $O_k(t^2)$，因为前两项 Taylor 系数精确抵消。零阶的实部至多 $-c t^2$，由二阶正下界和三阶余项选 $\epsilon$ 充分小。每个固定 $t$ 上，对数在 $C^k$ 下趋于
$-t^2 P\alpha(\alpha-1)y^{\delta(\alpha-2)}/2$。指数的导数受多项式乘高斯核支配，故这段积分趋于相应高斯密度在零处的值，且有全部导数收敛。

为核对剩余频带，对 $E_{h_y} e^{i\theta(S_L-jy)}$ 作 $k$ 次微分。每项除了中心相位及其导数，只需上盖
$$
               E_{h_y}[S_L^a e^{i\theta S_L}],\qquad 0\le a\le k .
$$
将大盒切成数量固定且大于 $k$ 的同阶子盒，展开 $S_L^a$ 后每项必留一枚不读的完整立方。按[全频率稿 (3)](box-wave.md)给这项指数上盖，再乘子盒和的乘积绝对一次矩。由 Hölder 及正场 GKS，子盒和的偶矩至多全盒同阶偶矩，全盒的 $2m$ 阶矩由压强导数至多 $C_m j^{2m}$。于是以上混合项至多 $C_k j^a e^{-c_k K(|\theta|T_r)^\zeta}$，$\zeta>1$，$\epsilon$ 固定后可调小常数。各 $S_L$ 因子都伴随 $h_y$ 对 $y$ 的某阶导数，后者 $O_k(1/T_r)$。归一化项也只给 $K$ 的固定次幂，相位导数给 $O(|\theta| j)$。令 $v=|\theta|T_r$，总费用至多
$$
         C_k\sqrt K\int_\epsilon^\infty
             (1+K+K v)^{C_k} e^{-c_k K v^\zeta}\,dv\longrightarrow0 .
$$
故即使 $T_r$ 远大于 $e^K$ 也能得到 (3) 的导数精度。
