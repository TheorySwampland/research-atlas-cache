# 一个改动槽与固定的两份外响应

沿用[固定插槽 (1)](slot.md)的输入。记 $X$ 是任一 $\dim\mathcal W(X)\ge2$ 的实际切线。取 $\Lambda=\Lambda_X$ 和任一不与它成比例的 $U\in\mathcal W(X)$。不必另选这两份响应。对任意非零非负光滑紧支 $w$，置
$$
      \widehat w=w/F_X(w),\qquad
      R(w)=\frac{U(\cos X(\widehat w))}{\Lambda(\cos X(\widehat w))}.
$$
由[严格热插入](strict.md)，分母严格负。故 $R$ 在正窗锥上沿正线段实解析，局部也允许向正区内作小的实扰动。

**结论。** 在任意固定的非零正窗 $v$ 附近，只需在其正区内一枚任意预定的小球 $O$ 添加任意小量的同一非负窗，就能在重新首根定标后使[固定插槽 (1)](slot.md)中的 $m=1$ 成立。使用的响应是 $U$ 扣去新基准窗的 $R$ 倍热项。新基准窗和被替换槽与阶数 $k$ 无关。

## 证明

先将 $v$ 定标为首根一，置 $H=U-R(v)\Lambda$。按[固定插槽稿](slot.md)取 $0\le g\le v$ 支在 $O$，使
$$
      s\longmapsto H\big(\cos X(\widehat{v+s g})\big)
$$
在零有有限正消失阶 $m$。除以相应的非零热项，得到 $R(v+s g)-R(v)$ 仍有相同消失阶。因而每个充分小的 $s>0$ 都满足
$$
                      \frac{d}{ds}R(v+s g)\ne0.
$$
固定这样的 $s$，取
$$
        v'=\widehat{v+s g},\qquad
        g'=g/F_X(v+s g),\qquad
        H'=U-R(v')\Lambda .
$$
则 $g'\le v'$，且 $H'(\cos X(\widehat{v'+u g'}))$ 在 $u=0$ 的导数就是上式非零量乘 $\Lambda(\cos X(v'))$。故消失阶为一。若 $T'$ 表 $-H'(\cos X(f))/M(f)$ 在原点的 Taylor 型，则
$$
 \lim_{k\to\infty} 2k\,T'_{2k}[(v')^{[2k-1]},g']
       =-\lim_{k\to\infty} 2k\,T'_{2k}[(v')^{[2k-1]},v'-g']\ne0 .
$$
两个极限都有指数余项。因 $R$ 零次齐次，也可不先给原窗定标，只改变所加窗的幅度。证毕。

## 与 C 的关系

如果每条实际切线上，对于任一 $U\in\mathcal W(X)$，都能在某枚非零正窗及其正区内一小球上排除上述单槽异号现象对所有小的正向扰动出现，则 $\mathcal W(X)$ 必为一维，由[第二标量](../mirror/scalar.md)推出 C。此处只消掉了插槽数的变化，仍未从原格推出该排除条件。
