# 由一维主值控制微分同翻费用的对数率

固定题定三维单位最近邻零场无限自由精确临界态，固定整数倍率 $k$。使用[常权复制 (1)–(11)](decision.md)、[乘积下盖 (1)–(7)](product.md)及[逐槽投影 (1)–(7)](projection.md)的候选输入。以下的主值只给单方向上盖。未证明该值是实际费用的精确衰减率，也不支持由此断言已有 Comparator C。

## 结果

沿用[乘积稿 (1)](product.md)所有记号，尤其 $X,Y$ 为两个共同实现的实际极限，$T_i$ 是拉回立方上负三阶磁荷导数张量，$d_i$ 是常窗方差。给定 $s\in\mathbb R$，令
$$
       v(s)=\frac1{18}
          \left\|\frac{T_X-e^{2s}T_Y}{d_X+e^{2s}d_Y}\right\|_2^2 .
$$
若两张量不成比例，则 $v$ 有一致严格正下界，定义
$$
        \boxed{\quad
        \Lambda(v)=\inf_{0\ne u\in C_c^\infty(\mathbb R)}
          \frac{\displaystyle\int_\mathbb R
                             (|u'|^2+\tfrac14 u^2)\,ds}
               {\displaystyle 2\int_\mathbb R u^2/v(s)\,ds} .
        \quad}                                                     \tag{1}
$$
成比例时定义 $\Lambda(v)=0$，即把分母允许为无穷大。称之为主值，等于越来越大有限区间上对应 Dirichlet 最低本征值的极限。不要求全直线上存在本征函数。

令 $\delta\downarrow0$，$t=j\delta^2\to\infty$，$t\le C_0\log(1/\delta)$，$C_0$ 任意预给。仍先按 $q=\delta$ 复制一次，再按 $q=1+\delta$ 复制 $j$ 次得原格表 $E$，最后一次常权复制得表 $E'$。则每个终深可以选择实际半径，使
$$
 \boxed{\qquad
   \limsup\frac{-\log\mathcal J_*(E)}{j\delta^2}\le\Lambda(v),
              \qquad
             J_f(E')/(M' b_{R'})\asymp\mathcal J_*(E).
 \qquad}                                                          \tag{2}
$$
可同时保留[整数标签上盖](walk.md)。因此若所取立方上两张量不成比例，费率有严格正下盖及 (1) 的上盖。若成比例，则该时钟上对数率趋零。当体窗规范相同且两点不同，取足够大的立方就可使两张量不成比例，由[两点短距恢复](../charge.md)得到。

一般有
$$
       \frac{\min_s v(s)}8\le\Lambda(v)
              \le\min\left(\frac{\kappa_X}{24d_X^2},
                           \frac{\kappa_Y}{24d_Y^2}\right).
                                                                    \tag{3}
$$
因此相比[无投影的乘积系数](product.md)中两项的和，至少降到较小的一项。若两层 $\kappa_i/d_i^2$ 相等，(3) 右式仍严格。$v$ 在改变两份原始场单位以后只差 $s$ 的平移，(1) 不变。尤其 $b_{kR}/b_R\to\lambda$ 的单位比不进入最终主值。

## 费用权连同报告移动

先设在立方上 $X$ 和 $\lambda Y$ 的归一磁荷不同。按[乘积稿末节](product.md#固定失配时两个修正项的大小)，在
$$
                      l\ge l_0=\lceil C\delta^{-1}\log(1/\delta)\rceil
$$
有 $H_l\succeq(1-o(1))\delta D_1^{-1}$，$D_1=\operatorname{diag}(d_X,d_Y)$。也有
$$
          H_l/\delta=D_1^{-1}+o(1)
                             \quad(l\ge l_0)                       \tag{4}
$$
在算子范数下一致。确实令 $x_l=(H_l)_{ii}/\delta$，已知 $x_l$ 一致有界，故
$$
       x_{l+1}\le x_l+\delta(x_l-d_i x_l^2)+C\delta^2.
$$
主函数在此区间递增且固定 $1/d_i$，超过固定点的正部至多乘 $1-\delta$ 再加 $C\delta^2$，给出相应对角上盖。非对角由前面的半正定下盖与对角上盖得到。对真实表可作同一精度的选择，因为每个终深先做逐次极限。

前面 $l_0$ 个复制步的 $l_0\delta^2=o(1)$。用[乘积稿 (4)–(6)](product.md)即可把该处的 $\mathcal J_*$ 做到 $1-o(1)$，故此处的 $\mathfrak J(a,b)$ 对所有权下盖 $(1-o(1))\min(a,b)$。这里仅为少写下标，后一段也可从 $l_0+1$ 步开始。

此后取任一当前费用权 $a,b>0$。按[投影 (3)–(4)](projection.md)使用随权而变的报告 $P_X,P_Y$，写
$$
           s=\log(\lambda a/b),\qquad
          E(P_X-P_Y)^2=\delta^2(v(s)+o(1)).
                                                                    \tag{5}
$$
上式误差对 $a,b$ 一致。事实上 $r=\lambda_R a/b$，$r/e^s$ 与一之差可取任意小，由 (4)
$$
             \rho^2=\frac{\delta(1+o(1))}{d_X+r^2 d_Y}
$$
对 $r\in[0,\infty]$ 一致。按[投影 (4)](projection.md)及三次张量小区强收敛，代入即得 (5)。下一步的费用权是 $(aP_X,bP_Y)$。因此 $s$ 在报告中移动，不可逐步强制在 $v$ 的极小点。

## 正齐次比较函数

任取 $\mu>\Lambda(v)$。存在全实轴光滑严格正函数 $\phi$ 满足
$$
 \begin{gathered}
    \phi(s)\le C_\phi e^{-|s|/2},\qquad
       |\phi^{(l)}(s)|\le C_\phi\phi(s)\quad(1\le l\le3),\\
         \frac{v(s)}2(\phi''(s)-\phi(s)/4)
                                      \ge-\mu\,\phi(s).
 \end{gathered}                                                       \tag{6}
$$
先假设 $v>0$。选一个有限区间使 Dirichlet 主值 $\mu_0<\mu$。按分母归一极小化分子，有界区间上由一维 $H^1$ 紧嵌入得到极小元。取绝对值并作一阶变分，解
$$
                -u''+u/4=2\mu_0 u/v .
$$
常微分方程唯一性给内部严格正和两端的非零内法向导数。在一个内最大点两侧，分别选 $u'/u=1,-1$ 的内点，保留其间部分，向外接与值和一阶导数都相同的指数尾 $C e^{s}$ 和 $C'e^{-s}$。拼接后在分布意义保持上式左端至多为右端，因两尾上左端为负，连接无一阶跳变。用小支撑的非负光滑概率核磨光，$v$ 的比值在该支撑宽内一致接近一，故可把 $\mu_0$ 放宽到 $\mu$ 得 (6)。固定参数下所有导数相对自身有界，两个尾部保留。若 $v$ 有零点，先取 $v+\eta$，$\eta>0$。由在该点非零的一个固定测试，$\int u^2/(v+\eta)\to\infty$，故相应主值可以任意小。按此证明 (6) 后再用 $0\le v\le v+\eta$ 即可。

取
$$
            B(a,b)=\sqrt{ab}\,\phi(\log(\lambda a/b))
$$
并乘正常数使 $0\le B\le\min(a,b)$，轴上连续取零。利用 (5) 得
$$
 \begin{split}
       E B(aP_X,bP_Y)
          &\ge B(a,b)+
               \tfrac12\sqrt{ab}
                  \big(\phi''(s)-\tfrac14\phi(s)\big)
                                    E(P_X-P_Y)^2
                                  -C_\phi\delta^3 B(a,b)\\
          &\ge\big[1-(\mu+o(1))\delta^2\big] B(a,b).
 \end{split}                                                       \tag{7}
$$
这里第一行按已经调整的 $\phi$ 写。为证它，在 $|P_i-1|\le1/2$ 上把 $B(a x,b y)$ 在 $(1,1)$ 二阶展开。其两个一次系数乘的是中心化量。两个纯二阶偏导都为 $\sqrt{ab}(\phi''-\phi/4)$，交叉项为相反数。由 (6)，三阶余量至多 $C_\phi B(a,b)(|x-1|+|y-1|)^3$。坏集上丢掉非负左边，只须支付二次多项式的绝对值期望。由[投影 (3)](projection.md)的四阶上盖，该损失是 $O_\phi(\delta^4)B(a,b)$，证明 (7)。轴上直接成立。

现在归纳用下盖 $\mathfrak J_l(a,b)\ge u_l B(a,b)-e_l(a+b)$。初始可用 $u_{l_0}=1-o(1),e_{l_0}=0$。按[投影 (3)](projection.md)和 (7)，每步 $u_l$ 乘 $1-(\mu+o(1))\delta^2$，$e_l$ 增加至多 $C_m\delta^{m+1}$，因为两份密度各有积分一，逐步大半径误差可选小于 $\delta^{m+1}$。取 $m>3+C_0(\mu+1)$，则 $e_{j+1}=o(e^{-(\mu+1)t})$。在 $a=b=1$ 取值，$B(1,1)$ 固定严格正，即得 (2) 的 $\mu$ 版本。送 $\mu\downarrow\Lambda(v)$，可在选表精度中同时满足可数列中的任意有限初段，再对角选取。末次通过[一次复制 (3)](decision.md)换至固定正负体窗。

若 $X$ 与 $\lambda Y$ 在本立方上的全部磁荷相同，(2) 的矩阵从第一步至最后一步都为同方向秩一，此处指[乘积稿 (2)](product.md)的矩阵。按[三槽对称化 (7)](symmetry.md)，原来乘积试验中的 $D_l^2=O(\delta^3)$，实际选表时可同时使矩阵与张量误差小于该精度所需。$j\delta^3\to0$，故其两份乘积测度的亲和度趋一，按 Cauchy 其总变差趋零。因此 $\mathcal J_*$ 可达到 $1-o(1)$。这也覆盖了无需 (4) 的情况。

## 主值的大小

(3) 左侧由分子去掉导数项，右侧由把长区间的低频测试移向任一端得到。更具体地，记
$$
     U=T_X/(\sqrt{18}d_X),\qquad W=T_Y/(\sqrt{18}d_Y),\qquad
     \theta(s)=\frac{d_X}{d_X+e^{2s} d_Y}.
$$
则 $v(s)=\|\theta(s) U-(1-\theta(s))W\|^2$。设 $a=\|U\|^2,b=\|W\|^2,c=\langle U,W\rangle>0$。有
$$
        A=a+b+2c,\qquad \theta_*=(b+c)/A,\qquad
              v(s)=\epsilon^2+A(\theta(s)-\theta_*)^2,\quad
                        \epsilon^2=(ab-c^2)/A.
$$
特别地，$a=b$ 时在全部有限 $s$ 上有 $v(s)<a$。若 $\epsilon>0$，取一枚光滑截断，固定内区间等于一，两边在越来越长的距离下降至零，使 $\int |u'|^2$ 任意小。此时 $\int u^2(a/v-1)$ 在内区间有严格正下盖，故 $\Lambda(v)<a/8$。若 $\epsilon=0$ 已有 $\Lambda=0$。

当 $\epsilon\downarrow0$ 而 $a,b,d_X,d_Y$ 留在固定正紧区间时，有更准确的
$$
 \boxed{\quad
       \Lambda(v)=
        \frac{\epsilon\sqrt A\,|\theta'(s_*)|}{2\pi}
                      \big(1+O(\epsilon\log(1/\epsilon))\big),
              \qquad \theta(s_*)=\theta_* .
 \quad}                                                            \tag{8}
$$
事实上 $\mathcal E(u)=\int(|u'|^2+u^2/4)$ 满足 $|u(s)|^2\le\mathcal E(u)$。在 $s$ 两侧分别展开 $|u'\pm u/2|^2$ 并积分即可，等号由 $e^{-|x-s|/2}$ 取得。将分母积分分成 $|s-s_*|\le1$ 与外部，外部至多 $C\mathcal E(u)$，内部至多
$$
        \mathcal E(u)
             \left[\frac{\pi}{\epsilon\sqrt A|\theta'(s_*)|}
                         +O(\log(1/\epsilon))\right].
$$
这里在内部换元 $w=\sqrt A(\theta(s)-\theta_*)$，Jacobi 因子的误差为 $O(|w|)$。反向取等号指数窗，其 $u^2$ 在内部与一相差 $O(|s-s_*|)$，给相同误差。固定 $\epsilon>0$ 时该测试可由紧支光滑窗于 $H^1$ 逼近，证 (8)。因此两三次核接近同一射线时，上盖与横向距离为同一首阶，即使原来的两个单层系数都有固定正下界。

## 待证

本页的正齐次比较函数未给出最优读数。尤其 (7) 的首项已使用联合槽的对称性，仍可能允许实际梯度不能实现的逐状态选择。反方向只用到整数标签的严格正常数。适用范围也包括在同一候选律上先作两个固定非相似坐标拉回的对应估计，只要上游的几何常数作相应调整。在该类问题上可出现真失配，故相同阶的两边界不能单独承担对原模型的选择。
