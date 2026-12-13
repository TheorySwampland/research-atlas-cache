# 平直角处的位移系数

采用[折角 (1)–(3)](cusp.md)及[两臂估计 (1)–(2)](cusp-shell.md)。只要同一磁切线满足 D，就有
$$
       \boxed{\qquad
              b_X(\theta)=\frac{C_X(1)}{12}\,\theta^2
                                       +O(|\theta|^{2+\eta}),\quad
                             \theta\longrightarrow 0 .
               \qquad}                                                       \tag{1}
$$
$\eta>0$，$C_X(1)>0$ 是以**真实平移**归一的[位移二点](displacement-ward.md)常数。直线为 $\theta=0$，用对数配分的正号。若以自由能写，扣除直线后的对数项相应取负。没有要求 E 或整列 C。

## 以一致误差求两次和

更一般地，在任意原磁列的极限上，令 $H=2^N$，$p=\tan\theta$，$0<|p|=t$ 充分小。则
$$
     \boxed{\quad L_X(\theta,-\theta;H)=
           -p^2\int_1^H\!\!\int_1^H r u\, C_X(r+u)\,dr\,du
                                      +O(N t^{2+\eta}) . \quad}            \tag{2}
$$
格上把两条臂的终点都从一逐二幂伸到 $H$。两次望远镜差给出[两臂稿](cusp-shell.md)的 $\Delta_{2^i,2^j}$ 之和，$0\le i,j<N$。这一步只在格上作，单份配分不需要极限。先固定 $N,t$ 送格距零。尺度比不超过 $t^{-\kappa}$ 的配对至多 $C N(1+|\log t|)$ 个，按该稿 (2) 相加。其余配对按该稿 (1) 作几何级数求和，上盖为 $C N t^{2+\kappa(1+\epsilon)}$。相应积分的尾也可如此，因 $C_X(r)\lesssim r^{-4}$，单对积分至多 $C2^{-2|i-j|}$。取 $\eta$ 严格小于两个剩余正幂，得 (2)。特别在没有 D 时，负对数相互作用的量级亦为 $t^2\log H$。

在 D 下 $C_X(r)=C_X(1)r^{-4}$。令 $v=u/r$，则
$$
     \int_1^H\!\!\int_1^H\frac{ru}{(r+u)^4}\,du\,dr
       =\int_1^H \frac{dr}{r}\int_{1/r}^{H/r}\frac{v}{(1+v)^4}\,dv
       = \frac16\log H+O(1).
$$
内积分补到 $(0,\infty)$ 的误差至多 $C(r^{-2}+(r/H)^2)$。两条斜臂合起来是一条直线，故[角公式 (3)](cusp.md)在除以 $\log H$ 后趋于 $-2b_X(\theta)$。用 (2) 先固定 $t$ 令 $N\to\infty$ 即得 (1)。因而 $b_X$ 对正折角严格递增，这是凸性和原点附近严格正性的推论。未从分离二阶导数直接推同一点的二次响应。
